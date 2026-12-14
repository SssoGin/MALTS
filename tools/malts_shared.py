"""One update channel per installed lifecycle. No configuration is trusted from a checkout."""
from __future__ import annotations

from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import re
import time
import uuid

import malts_team as api
from malts_team import Stop, load, local, require, save, version
from malts_lifecycle import (LOCK_RELATIVE, TRANSACTIONS_RELATIVE, LifecycleError,
                             resolve_discovery, verify_installed_generation_envelope)
from v2_runtime_mutex import RuntimeMutex, RuntimeMutexBusy

AREA = Path("state/shared-updates")
FIRST = (2, 5, 0)
SCHEMA = "malts.shared/v1"


def key(path):
    return hashlib.sha256(os.path.normcase(str(path)).encode()).hexdigest()


def read_policy(base):
    f = local(base / AREA / "projects.json")
    data = load(f) if f.exists() else dict(schema=SCHEMA, owner=key(base), enabled=True, projects={})
    require(data.get("schema") == SCHEMA and data.get("owner") == key(base)
            and type(data["enabled"]) is bool and isinstance(data["projects"], dict), "SHARED_POLICY_REVIEW")
    for k, row in data["projects"].items():
        path = Path(row["path"])
        require(path.is_absolute() and k == key(path) and row["mode"] in {"follow", "pause", "hold"}
                and Path(row["state"]).is_absolute(), "SHARED_PROJECT_REVIEW")
        if row["mode"] == "hold":
            require(FIRST <= version(row["pin"]) < (3, 0, 0), "SHARED_PIN_REVIEW")
    return data


def active(tool):
    fact = resolve_discovery(tool)
    base = local(fact["lifecycle_root"])
    root = local(fact["malts_root"])
    require(root == base / "generations" / ("malts-v" + fact["version"])
            and FIRST <= version(fact["version"]) < (3, 0, 0), "SHARED_INSTALL_REQUIRED")
    require(local(root / "tools/malts_team.py") == Path(api.__file__).absolute()
            and local(root / "tools/malts_shared.py") == Path(__file__).absolute(), "USE_ORIGINAL_INSTALL")
    require(not local(base / LOCK_RELATIVE).exists(), "LIFECYCLE_BUSY")
    transactions = local(base / TRANSACTIONS_RELATIVE)
    require(not transactions.exists() or not any(transactions.iterdir()), "LIFECYCLE_PENDING")
    return base, root, fact


def verified_root(base, target):
    """Only an installed, registered and byte-verified generation may service a hold."""
    require(FIRST <= version(target) < (3, 0, 0), "VERSION_NOT_SELECTABLE")
    registry = load(base / "registry/installation_registry.json")
    rows = [r for r in registry["generations"] if r["version"] == target]
    require(registry["lifecycle_state"] == "stable" and len(rows) == 1, "VERSION_NOT_INSTALLED")
    row = rows[0]
    folder = local(base / "generations" / ("malts-v" + target))
    require(row["generation_id"] == folder.name and Path(row["root"]) == folder
            and row["state"] in {"retiring", "active"}, "VERSION_NOT_SELECTABLE")
    envelope = verify_installed_generation_envelope(folder)
    require(row["generation_manifest_sha256"] == api._digest((folder / "generation_manifest.json").read_bytes())
            and envelope["generation_manifest"]["artifact_sha256"] == row["artifact_sha256"],
            "VERSION_IDENTITY_CONFLICT")
    return folder, row["artifact_sha256"]


def check_binding(row, view):
    require(Path(row["state"]) == Path(view["state_dir"]) and row["project"] == view["project_id"]
            and row["epoch"] == view["epoch"], "WORKSPACE_BINDING_CHANGED")


def settled(base):
    marker = local(base / AREA / "pending.json")
    require(not marker.exists() or load(marker)["pending"] is False, "REVIEW_ORIGINAL_TRANSACTION")


def check_held_request(base, current, loaded, path, state_dir):
    """Called inside the original lifecycle mutex, only for an explicit retained CLI request."""
    settled(base)
    path = local(path)
    row = read_policy(base)["projects"].get(key(path))
    require(row and row["mode"] == "hold" and Path(row["path"]) == path, "PROJECT_NOT_HELD")
    selected, _ = verified_root(base, row["pin"])
    require(loaded == selected and selected != current and Path(row["state"]) == local(state_dir),
            "HELD_WORKSPACE_MISMATCH")
    require(load(selected / "runtime/v2_runtime_contract.json") == load(current / "runtime/v2_runtime_contract.json"),
            "RUNTIME_CONTRACT_CHANGED")
    check_binding(row, api.workspace(current, path))


def check_following_store(base, current, state_dir):
    settled(base)
    for row in read_policy(base)["projects"].values():
        if Path(row["state"]) == Path(state_dir).absolute() and row["mode"] == "hold":
            require(row["pin"] == current, "USE_SELECTED_CLI")


def watched(policy, root):
    paths = []
    for row in policy["projects"].values():
        path = local(row["path"])
        require(path.is_dir(), "TRACKED_WORKSPACE_MISSING")
        check_binding(row, api.workspace(root, path))
        paths.append(path)
    return paths


def guard_activation(base, plan, context):
    """Run under lifecycle exclusion, after plan validation and before any mutation."""
    pending = local(base / AREA / "pending.json")
    if not pending.is_file():
        return
    receipt = load(pending)
    if not receipt.get("pending"):
        return
    require(plan["operation"] == "update" and plan["plan_hash"] == receipt["hash"]
            and plan["operation_id"] == receipt["operation"] and context["target_version"] == receipt["version"],
            "REVIEW_ORIGINAL_TRANSACTION")
    policy = read_policy(base)
    require(policy["enabled"] and receipt["policy"] == key_of_policy(policy)
            and set(receipt["guards"]) == set(policy["projects"]), "SHARED_POLICY_CHANGED")
    for k, row in policy["projects"].items():
        require(api.idle(dict(state_dir=row["state"])) == receipt["guards"][k], "WORKSPACE_CHANGED")


def key_of_policy(policy):
    return hashlib.sha256(json.dumps(policy, sort_keys=True).encode()).hexdigest()


def protected_versions(base):
    """Retirement excludes pinned, last rollback and unresolved generations."""
    home = local(base / AREA)
    if not home.exists():
        return set()
    policy = read_policy(base)
    protected = {r["pin"] for r in policy["projects"].values() if r["mode"] == "hold"}
    marker = local(home / "pending.json")
    if marker.exists():
        receipt = load(marker)
        require(not receipt["pending"], "REVIEW_ORIGINAL_TRANSACTION")
        if receipt.get("previous"):
            protected.add(receipt["previous"])
    return protected


def _recover(base, root, tool, policy):
    """A lost parent response can be settled only against the actual committed transaction."""
    f = local(base / AREA / "pending.json")
    if not f.exists():
        return False
    receipt = load(f)
    if not receipt["pending"]:
        return False
    history = local(base / "state/audit/current-binding.audit.json")
    require(history.is_file(), "REVIEW_ORIGINAL_TRANSACTION")
    audit = load(history)
    require(audit["operation_id"] == receipt["operation"] and audit["outcome"] == "ACTIVE"
            and audit["operation"] == "update" and audit["details"]["plan_hash"] == receipt["hash"]
            and audit["details"]["generation_id"] == root.name == "malts-v" + receipt["version"]
            and receipt["policy"] == key_of_policy(policy), "REVIEW_ORIGINAL_TRANSACTION")
    verified_root(base, receipt["version"])
    py, hosts = api.host_args(root, tool)
    require(api.life(py, root, "doctor", *hosts)["status"] == "HEALTHY", "RECOVERY_DOCTOR_REVIEW")
    paths = watched(policy, root)
    current = api.snapshots(root, paths)
    require({key(Path(p)): s["fingerprint"] for p, s in current.items()} == receipt["guards"],
            "RECOVERY_WORKSPACE_REVIEW")
    save(f, {**receipt, "pending": False, "reconciled": True})
    return True


def _register(policy, root, path):
    """Remember only this explicitly selected workspace and its verified runtime binding."""
    view = api.workspace(root, path)
    k = key(path)
    if k not in policy["projects"]:
        old = local(api.project_home(path) / "channel.json")
        prior = load(old) if old.exists() else {}
        api.slot_records(prior)
        # Never demote a newer private copy or silently lose a prior opt-out.
        slot = prior.get("active")
        if slot:
            current = version(root.name.removeprefix("malts-v"))
            require(version(slot["version"]) <= current, "NEWER_PROJECT_VERSION")
            if version(slot["version"]) == current:
                require(slot["artifact"] == load(root / "artifact_identity.json")["artifact_sha256"],
                        "LEGACY_IDENTITY_CONFLICT")
        mode = "pause" if prior.get("mode") in {"pause", "hold"} else "follow"
        policy["projects"][k] = dict(path=str(path), state=view["state_dir"], project=view["project_id"],
                                     epoch=view["epoch"], mode=mode)
    row = policy["projects"][k]
    check_binding(row, view)
    return row


def _select(base, root, fact, row, mcp, status):
    v, digest = fact["version"], fact["artifact_sha256"]
    result = dict(status=status, scope="shared", version=v)
    if row and row["mode"] == "hold" and row["pin"] != v:
        held, digest = verified_root(base, row["pin"])
        require(load(held / "runtime/v2_runtime_contract.json") == load(root / "runtime/v2_runtime_contract.json"),
                "RUNTIME_CONTRACT_CHANGED")
        result.update(version=row["pin"], runtime_root=str(held), installed_version=v,
                      retained_workspace=row["path"], mcp="USE_SELECTED_CLI", artifact_sha256=digest)
    elif mcp:
        loaded_version, loaded_hash = mcp
        result["mcp"] = ("MATCH" if loaded_version == v and loaded_hash and loaded_hash.lower() == digest.lower() else
                         "VERSION_ONLY" if loaded_version == v and not loaded_hash else "RECONNECT")
    return result


def _control(command, base, root, policy, path, row, pin):
    """Called with both selection and lifecycle exclusion. Never touch user databases."""
    if command in {"pause-all", "resume-all"}:
        policy["enabled"] = command == "resume-all"
    elif command == "forget":
        require(row and (row["mode"] != "hold" or not path.exists()), "RESUME_OR_UNKNOWN_WORKSPACE")
        if path.exists():
            view = api.workspace(root, path)
            check_binding(row, view)
            api.idle(view)
        del policy["projects"][key(path)]
    elif command in {"hold", "resume", "pause", "rollback"}:
        view = api.workspace(root, path)
        check_binding(row, view)
        api.idle(view)
        if command in {"hold", "rollback"}:
            target = pin or root.name.removeprefix("malts-v")
            if command == "rollback":
                marker = local(base / AREA / "pending.json")
                target = load(marker).get("previous") if marker.exists() else None
                require(target, "NO_SHARED_ROLLBACK")
            held, _ = verified_root(base, target)
            require(load(held / "runtime/v2_runtime_contract.json") == load(root / "runtime/v2_runtime_contract.json")
                    and api.workspace(held, path) == view, "INCOMPATIBLE_HOLD")
            row.update(mode="hold", pin=target)
        else:
            require(command != "pause" or row["mode"] != "hold", "RESUME_HOLD_FIRST")
            row.pop("pin", None)
            row["mode"] = "follow" if command == "resume" else "pause"


def _ready(base, tool, path, command, pin, mcp):
    """Short critical section: no downloads, lifecycle execution or cross-project scans."""
    with closing(RuntimeMutex(base)) as mutex:
        mutex.acquire(timeout_ms=250 if command == "project" else 0)
        check, root, fact = active(tool)
        require(check == base, "INSTALLATION_CHANGED")
        policy = read_policy(base)
        last = key_of_policy(policy)
        row = policy["projects"].get(key(path))
        folder = local(base / AREA)
        marker = local(folder / "pending.json")
        if command == "inspect":
            result = _select(base, root, fact, row, mcp, "INSPECTED")
            result.update(enabled=policy["enabled"], tracked=len(policy["projects"]),
                          project_mode=row["mode"] if row else "untracked",
                          pending=marker.exists() and load(marker)["pending"], writes_performed=False)
            if marker.exists():
                result["previous"] = load(marker).get("previous")
            return result, None
        if marker.exists() and load(marker)["pending"]:
            raise Stop("REVIEW_ORIGINAL_TRANSACTION")
        if not row and command not in {"forget", "pause-all", "resume-all"}:
            row = _register(policy, root, path)
        if command != "project":
            _control(command, base, root, policy, path, row, pin)
        if last != key_of_policy(policy):
            save(folder / "projects.json", policy)
        status = None
        if command != "project":
            status = command.upper()
        elif row["mode"] != "follow":
            status = row["mode"].upper()
        elif not policy["enabled"]:
            status = "PAUSED_ALL"
        if row and row["mode"] == "hold":
            check_binding(row, api.workspace(root, path))
        if status:
            return _select(base, root, fact, row, mcp, status), None
        return None, (root, fact, policy, row)


def _update(base, root, tool, fact, policy, row, idle_ok, mcp):
    area = base / AREA
    f = local(area / "check.json")
    now = int(time.time())
    cache = load(f) if f.exists() else {}
    stamp = [fact["version"], fact["artifact_sha256"]]
    if cache.get("binding") == stamp and api.clock_valid(cache, now):
        return _select(base, root, fact, row, mcp, cache["status"])
    if not idle_ok:
        return _select(base, root, fact, row, mcp, "DEFER_UNTIL_IDLE")
    marker = local(area / "pending.json")
    try:
        meta, expires = api.weekly_release(area / "channel", root)
        target = meta["version"]
        require(version(target)[0] == 2, "MAJOR_REVIEW_REQUIRED")
        if version(target) <= version(fact["version"]):
            status = "CURRENT" if target == fact["version"] else "AHEAD_NO_DOWNGRADE"
        else:
            verified_root(base, fact["version"])
            from mcp_config_check import MAX_WORKSPACES
            require(len(policy["projects"]) <= MAX_WORKSPACES, "TRACKED_WORKSPACE_LIMIT")
            paths = watched(policy, root)
            before = api.snapshots(root, paths)
            # One verified ZIP per installation and digest. Retry does not redownload.
            # Keep extraction under the Windows path budget. A short directory key is
            # only a locator. The full digest and byte count are always revalidated.
            package = local(area / "pkg" / meta["sha256"][:16])
            package.mkdir(parents=True, exist_ok=True)
            folder = local(package / uuid.uuid4().hex[:8])
            folder.mkdir()
            release = api.stage(meta, folder, cache=package)
            require(load(release / "lifecycle_artifact/payload/runtime/v2_runtime_contract.json")
                    == load(root / "runtime/v2_runtime_contract.json"), "RUNTIME_CONTRACT_CHANGED")
            api.apply_release(root, tool, paths, release, target, folder, area,
                              binding=(policy, before))
            # Re-discover through the original host. The updater still runs from the old generation.
            live = resolve_discovery(tool)
            require(live["version"] == target and Path(live["lifecycle_root"]) == base, "ACTIVATION_REVIEW")
            stamp = [target, live["artifact_sha256"]]
            status = "UPDATED"
    except Exception as exc:
        if marker.exists() and load(marker)["pending"]:
            raise Stop("REVIEW_ORIGINAL_TRANSACTION") from exc
        require(active(tool)[1] == root, "DISCOVERY_CONFLICT")
        code = str(exc) if isinstance(exc, Stop) else type(exc).__name__
        if code in {"REGISTERED_WORK_PENDING", "WORKSPACE_CHANGED", "PRECONDITION_CHANGED",
                    "RUNTIME_BUSY", "RUNTIME_MUTEX_BUSY"}:
            return _select(base, root, fact, row, mcp, "DEFER_UNTIL_IDLE")
        status = "DEFERRED_" + code
        expires = now + 3600
    try:
        save(f, dict(binding=stamp, checked=expires - (3600 if status.startswith("DEFERRED_") else api.WEEK),
                     next=expires, status="CURRENT" if status == "UPDATED" else status))
    except OSError:
        if status != "UPDATED":
            return _select(base, root, fact, row, mcp, "DEFERRED_CHANNEL_WRITE")
    if status == "UPDATED":
        return dict(status=status, scope="shared", version=stamp[0], rediscover=True, reload_stale_hosts=True,
                    mcp="RECONNECT", artifact_sha256=stamp[1])
    return _select(base, root, fact, row, mcp, status)


def enter(path, tool, idle_ok, command="project", pin=None, mcp=None):
    require(command != "forget" or idle_ok, "FORGET_REQUIRES_IDLE")
    base, root, fact = active(tool)
    folder = local(base / AREA)
    require(not folder.is_relative_to(path) and not path.is_relative_to(folder), "CACHE_INSIDE_WORKSPACE")
    if command == "inspect":
        return _ready(base, tool, path, command, pin, mcp)[0]
    legacy = local(Path(os.environ["LOCALAPPDATA"]) / "MALTS/team-v1" / key(base)[:16])
    require(not (legacy / "pending.json").exists() or load(legacy / "pending.json").get("pending") is False,
            "REVIEW_ORIGINAL_TRANSACTION")
    require(not (legacy / "enrollment.json").exists() or not load(legacy / "enrollment.json")["paths"],
            "LEGACY_CHANNEL_REGISTERED")
    folder.mkdir(parents=True, exist_ok=True)
    with api.lock(folder, wait_ms=2000 if command == "project" else 0):
        try:
            if _recover(base, root, tool, read_policy(base)):
                return dict(status="RECOVERED_UPDATE", scope="shared", version=fact["version"],
                            rediscover=True, reload_stale_hosts=True, mcp="RECONNECT")
            result, args = _ready(base, tool, path, command, pin, mcp)
        except RuntimeMutexBusy:
            raise Stop("BUSY_RETRY_ENTRY") from None
        if result:
            return result
        root, fact, policy, row = args
        return _update(base, root, tool, fact, policy, row, idle_ok, mcp)
