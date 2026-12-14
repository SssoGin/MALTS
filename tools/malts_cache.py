"""Inspect or reversibly retire a single verified, unreferenced project version."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

if __name__ == "__main__" and sys.flags.isolated:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from malts_team import (Stop, identity, idle, load, local, locate, lock, project_home,
                        require, slot_records, verify_slot, workspace, save, version)


def _tree(folder, *, content=False):
    """Do not follow links, ignore errors or hash paths outside the selected folder."""
    digest = hashlib.sha256()
    size = 0
    pending = [folder]
    while pending:
        parent = pending.pop()
        with os.scandir(parent) as scan:
            entries = sorted(scan, key=lambda e: e.name)
        for item in entries:
            stat = item.stat(follow_symlinks=False)
            require(not item.is_symlink() and not getattr(stat, "st_file_attributes", 0) & 1024, "LINK_REVIEW")
            path = Path(item.path)
            if content:
                digest.update(path.relative_to(folder).as_posix().encode() + b"\0")
            if item.is_dir(follow_symlinks=False):
                pending.append(path)
                continue
            # Windows DirEntry.stat() does not populate the link count.
            require(path.stat(follow_symlinks=False).st_nlink == 1 and item.is_file(follow_symlinks=False), "LINK_REVIEW")
            size += stat.st_size
            if content:
                with path.open("rb") as stream:
                    digest.update(hashlib.file_digest(stream, "sha256").digest())
    return size, digest.hexdigest()


def _slot(home, folder, archived, entries, conflict):
    slot = folder.name
    ref, row = entries.get(slot, ("unknown", None))
    result = dict(slot=slot, location="retired" if archived else "project", reference=ref,
                  version=row["version"] if row else None, bytes=None, action=None)
    try:
        require(not conflict, "NAME_CONFLICT")
        local(folder)
        require(folder.is_dir(), "NOT_A_DIRECTORY")
        result["bytes"] = _tree(folder)[0]
        if ref in {"active","previous"}:
            require(not archived, "LIVE_REFERENCE_RETIRED")
            verify_slot(folder, row)
        if ref != "history":
            reason = {"active":"CURRENT", "previous":"ROLLBACK", "unknown":"UNTRACKED"}
            if not row and (folder/"attempt.json").exists():
                reason["unknown"] = "UNCOMMITTED_ATTEMPT"
            raise Stop(reason[ref])
        v = row["version"]
        allowed = {"life", "host", "MALTS-"+v, "MALTS-"+v+".zip", "verify.ps1", "install.json", "attempt.json"}
        require({p.name for p in folder.iterdir()} <= allowed, "UNRECOGNIZED_DATA")
        require(load(folder/"attempt.json") == dict(phase="VERIFIED", workspace_key=home.name,
                                                  slot=slot, target=v), "ATTEMPT_REVIEW")
        transactions = local(folder / "life/runtime/transactions")
        require(not transactions.exists() or not any(transactions.iterdir()), "PENDING_TRANSACTION")
        personal = local(folder / "life/user-data")
        require(not personal.exists() or not any(personal.iterdir()), "USER_DATA_PRESENT")
        verify_slot(folder, row, archived=archived)
        result.update(action="restore" if archived else "retire", reason="VERIFIED_HISTORY")
    except Stop as error:
        result["reason"] = str(error)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RecursionError):
        result["reason"] = "REVIEW_REQUIRED"
    return result


def inventory(home, *, shared=False):
    channel = local(home/"channel.json")
    entries = slot_records(load(channel)) if channel.is_file() else {}
    rows = []
    seen = set()
    for parent, archived in ((home,False), (local(home/"retired"),True)):
        if not parent.exists():
            continue
        for folder in sorted(parent.iterdir()):
            if not archived and folder.name in {"channel.json", "update.lock", "retired"}:
                continue
            if not re.fullmatch("[0-9a-f]{12}", folder.name):
                rows.append(dict(slot=folder.name, location="retired" if archived else "project",
                                 reference="unknown", action=None, reason="UNTRACKED", bytes=None, version=None))
                continue
            seen.add(folder.name)
            other = (home if archived else home/"retired") / folder.name
            rows.append(_slot(home, folder, archived, entries, os.path.lexists(other)))
    for missing in sorted(entries.keys()-seen):
        role, row = entries[missing]
        rows.append(dict(slot=missing, location="absent", reference=role, version=row["version"], action=None,
                         reason="MISSING", bytes=None))
    # A damaged channel can make a historical version the only viable fallback.
    # Never retire more slots until the live choice and rollback are accounted for.
    live = [r for r in rows if r["reference"] in {"active","previous"}]
    if (not shared and not any(r["reference"]=="active" for r in live)
            or any(r["reason"] not in {"CURRENT","ROLLBACK"} for r in live)
            or any(r["reason"] in {"MISSING","NAME_CONFLICT"} for r in rows)):
        for row in rows:
            if row["action"]=="retire":
                row.update(action=None, reason="CHANNEL_RECOVERY_REQUIRED")
    return dict(status="INVENTORY", writes_performed=False, slots=rows, freed_bytes=0,
                retirable_bytes=sum(r["bytes"] for r in rows if r["action"]=="retire"))


def _no_process_reference(folder):
    """Supplement explicit operator quiescence with a local Windows process check."""
    exe = shutil.which("pwsh.exe")
    require(exe and os.name=="nt", "PROCESS_CHECK_REQUIRED")
    code = r"""
$ErrorActionPreference = 'Stop'
$key = $env:MALTS_CACHE_SLOT.Replace('/','\')
foreach ($item in Get-CimInstance -ClassName Win32_Process) {
    if ($item.ProcessId -eq $PID) { continue }
    foreach ($value in @($item.ExecutablePath, $item.CommandLine)) {
        if ($value -and $value.Replace('/','\').IndexOf($key,[StringComparison]::OrdinalIgnoreCase) -ge 0) { exit 7 }
    }
}
exit 0
"""
    result = subprocess.run([exe, "-NoProfile", "-NonInteractive", "-Command", code],
                            capture_output=True, timeout=20, env={**os.environ, "MALTS_CACHE_SLOT": str(folder)})
    require(result.returncode == 0, "PROCESS_REFERENCE" if result.returncode == 7 else "PROCESS_CHECK_REQUIRED")


def _shared(path, tool, *, require_member):
    from malts_shared import active, check_binding, key, read_policy, verified_root, AREA
    base, root, fact = active(local(tool))
    member = read_policy(base)["projects"].get(key(path))
    area = local(base / AREA)
    if require_member:
        require(member and member["mode"] == "follow", "FOLLOW_SHARED_FIRST")
        pending = local(area / "pending.json")
        require(not pending.exists() or load(pending)["pending"] is False, "REVIEW_ORIGINAL_TRANSACTION")
        check_binding(member, workspace(root, path))
        verified_root(base, fact["version"])
    return base, root, area, fact


def shared_inventory(path, tool):
    """Report logical size once per generation and package, without any other project paths."""
    from malts_shared import read_policy, protected_versions
    base, root, area, fact = _shared(path, tool, require_member=False)
    pins = protected_versions(base)
    registry = load(base / "registry/installation_registry.json")
    generations = []
    for row in registry["generations"]:
        v = row["version"]
        version(v)
        folder = local(base / "generations" / ("malts-v" + v))
        require(Path(row["root"]) == folder and row["generation_id"] == folder.name, "GENERATION_CONFLICT")
        reason = ("CURRENT" if root == folder else "HELD_OR_ROLLBACK" if v in pins
                  else "CHECK_RETIREMENT_PLAN")
        generations.append(dict(version=v, reason=reason, bytes=_tree(folder)[0]))
    packages = []
    for parent in [local(area/"pkg"), local(area/"retired")]:
        if parent.exists():
            for folder in sorted(parent.iterdir()):
                require(local(folder).is_dir() and re.fullmatch("[a-f0-9]{16}", folder.name), "PACKAGE_REVIEW")
                packages.append(dict(slot=folder.name, location=parent.name, bytes=_tree(folder)[0]))
    return dict(status="SHARED_INVENTORY", installed_version=fact["version"], generations=generations,
                tracked=len(read_policy(base)["projects"]), packages=packages, writes_performed=False,
                freed_bytes=0)


def _preview_result(plan):
    digest = hashlib.sha256(json.dumps(plan, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return dict(status="PREVIEW", plan=plan, expected_hash=digest, writes_performed=False, freed_bytes=0)


def _migrate(path, tool, home, action):
    """Change references only. Physical retirement always has its own reviewed plan."""
    from malts_shared import key
    base, root, area, fact = _shared(path, tool, require_member=True)
    channel = local(home/"channel.json")
    data = load(channel)
    roles = slot_records(data)
    require(data.get("mode") in {None,"resume"}, "LEGACY_OPT_OUT")
    prior = data.get("shared_selection")
    if action == "migrate":
        require(not prior and data.get("active"), "NO_LEGACY_SELECTION")
        saved = {k:data[k] for k in ("active","previous") if data.get(k)}
        for row in saved.values():
            require(version(row["version"]) < version(fact["version"]) or
                    row["version"] == fact["version"] and row["artifact"] == fact["artifact_sha256"],
                    "NEWER_OR_CONFLICTING_COPY")
        data["shared_selection"] = dict(owner=key(base), slots={k:r["slot"] for k,r in saved.items()})
        data["history"] = data.get("history", []) + list(saved.values())
        for k in saved:
            data.pop(k)
    else:
        require(prior and prior["owner"] == key(base) and not data.get("active") and not data.get("previous"),
                "SHARED_SELECTION_CHANGED")
        require(set(prior["slots"]) in ({"active"},{"active","previous"}), "NO_ORIGINAL_SELECTION")
        saved = {k:roles[slot][1] for k,slot in prior["slots"].items()}
        data.update(saved)
        data["history"] = [r for r in data["history"] if r["slot"] not in prior["slots"].values()]
        del data["shared_selection"]
    slot_records(data)
    for row in saved.values():
        folder = local(home/row["slot"])
        require(folder.is_dir() and not os.path.lexists(home/"retired"/row["slot"]), "RESTORE_SLOT_FIRST")
        require(_slot(home, folder, False, {row["slot"]:("history", row)}, False)["action"] == "retire",
                "LEGACY_SLOT_REVIEW")
    plan = dict(action=action, channel=str(channel), channel_sha256=hashlib.sha256(channel.read_bytes()).hexdigest(),
                version=fact["version"], artifact=fact["artifact_sha256"], slots=[r["slot"] for r in saved.values()],
                updated_sha256=hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest())
    return _preview_result(plan), data


def _change_selection(path, tool, home, action, apply, expected_hash, idle_ok):
    if not apply:
        return _migrate(path, tool, home, action)[0]
    from v2_runtime_mutex import RuntimeMutex
    base, root, area, _ = _shared(path, tool, require_member=True)
    require(idle_ok and expected_hash and local(home/"update.lock").is_file(), "REVIEW_AND_IDLE_REQUIRED")
    with lock(area), lock(home), RuntimeMutex(base):
        check, data = _migrate(path, tool, home, action)
        require(check["expected_hash"] == expected_hash, "PLAN_CHANGED")
        _no_process_reference(home)
        idle(workspace(root, path))
        channel = local(home/"channel.json")
        require(hashlib.sha256(channel.read_bytes()).hexdigest() == check["plan"]["channel_sha256"], "PLAN_CHANGED")
        save(channel, data)
        require(load(channel) == data, "VERIFY_SHARED_SELECTION")
    return dict(status="MIGRATED" if action == "migrate" else "UNMIGRATED",
                writes_performed=True, freed_bytes=0, slots=check["plan"]["slots"])


def _package_plan(path, tool, action, slot):
    """Reversible move of a completed inactive distribution. Never move a generation."""
    from malts_shared import protected_versions
    from malts_team import MAX_ZIP, checked_extraction
    import zipfile
    require(re.fullmatch("[a-f0-9]{16}", slot or ""), "INVALID_PACKAGE_SLOT")
    base, root, area, fact = _shared(path, tool, require_member=True)
    origin, target = (local(area / name / slot) for name in ("pkg", "retired"))
    if action == "restore-package":
        origin, target = target, origin
    require(origin.is_dir() and not os.path.lexists(target), "PACKAGE_REVIEW")
    size, tree = _tree(origin, content=True)
    receipt = load(local(origin / "verified.json"))
    v = receipt["version"]
    require(version(v) < version(fact["version"]) and v not in protected_versions(base), "PACKAGE_IN_USE")
    archive = local(origin / f"MALTS-{v}.zip")
    require(archive.stat().st_size <= MAX_ZIP and archive.stat().st_nlink == 1, "PACKAGE_REVIEW")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    require(slot == digest[:16] and receipt["sha256"] == digest, "ZIP_HASH_MISMATCH")
    with zipfile.ZipFile(archive) as z:
        require(sum(i.file_size for i in z.infolist()) <= 256 * 1024 * 1024, "UNEXPECTED_ARCHIVE")
        release = checked_extraction(origin, dict(sha256=digest, version=v), z, receipt)
        bootstrap = z.read(f"MALTS-{v}/lifecycle_artifact/payload/scripts/Verify-MALTSBootstrap.ps1")
    for child in origin.iterdir():
        if child.name in (archive.name, "verified.json"):
            continue
        require(re.fullmatch("[a-f0-9]{8}", child.name) and child.is_dir(), "PACKAGE_REVIEW")
        for item in child.iterdir():
            if item == release:
                continue
            if item.name == "verify.ps1":
                require(item.read_bytes() == bootstrap, "PACKAGE_REVIEW")
            else:
                require(item.name == "update.json" and load(item)["execution_context"]["target_version"] == v,
                        "PACKAGE_REVIEW")
    return _preview_result(dict(action=action, version=v, slot=slot, active=fact["version"], bytes=size,
                                origin=str(origin), target=str(target), tree=tree, sha256=digest))


def _package_change(path, tool, action, slot, apply, expected_hash, idle_ok):
    if not apply:
        return _package_plan(path, tool, action, slot)
    from v2_runtime_mutex import RuntimeMutex
    require(idle_ok and expected_hash and os.name == "nt", "REVIEW_AND_IDLE_REQUIRED")
    base, root, area, _ = _shared(path, tool, require_member=True)
    with lock(area), RuntimeMutex(base):
        check = _package_plan(path, tool, action, slot)
        require(check["expected_hash"] == expected_hash, "PLAN_CHANGED")
        plan = check["plan"]
        origin, target = local(plan["origin"]), local(plan["target"])
        _no_process_reference(origin)
        _no_process_reference(target)
        idle(workspace(root, path))
        require(_package_plan(path, tool, action, slot) == check, "PLAN_CHANGED")
        target.parent.mkdir(exist_ok=True)
        os.rename(local(origin), local(target))
        try:
            verified = _tree(target, content=True) == (plan["bytes"], plan["tree"]) and not os.path.lexists(origin)
        except (OSError, Stop):
            verified = False
        status = "RETIRED" if action == "retire-package" else "RESTORED"
        return dict(status=status if verified else "MOVED_REVIEW_REQUIRED", slot=slot, writes_performed=True,
                    bytes=plan["bytes"], freed_bytes=0, expected_hash=expected_hash)


def preview(home, action, slot, *, shared=False):
    require(action in {"retire","restore"} and re.fullmatch("[0-9a-f]{12}", slot or ""), "INVALID_REQUEST")
    result = inventory(home, shared=shared)
    matches = [r for r in result["slots"] if r["slot"] == slot]
    require(len(matches)==1 and matches[0]["action"] == action, "PROTECTED_OR_UNKNOWN")
    require(not any(r["reason"] in {"MISSING","NAME_CONFLICT"} for r in result["slots"]), "INCOMPLETE_CHANNEL")
    live, archive = local(home/slot), local(home/"retired"/slot)
    origin, target = (live,archive) if action == "retire" else (archive,live)
    require(not os.path.lexists(target), "DESTINATION_EXISTS")
    size, tree = _tree(origin, content=True)
    plan = dict(action=action, slot=slot, origin=str(origin), target=str(target), bytes=size, tree=tree,
                channel_sha256=hashlib.sha256((home/"channel.json").read_bytes()).hexdigest())
    return _preview_result(plan)


def manage(path, tool, action="list", slot=None, *, apply=False, expected_hash=None, idle_ok=False):
    path, _ = locate(path)
    home = project_home(path)
    if action in {"retire-package", "restore-package"}:
        return _package_change(path, tool, action, slot, apply, expected_hash, idle_ok)
    if action == "shared-list":
        require(not apply and not slot and not expected_hash, "READ_ONLY")
        return shared_inventory(path,tool)
    if action in {"migrate","unmigrate"}:
        require(not slot, "CHANNEL_ONLY")
        return _change_selection(path, tool, home, action, apply, expected_hash, idle_ok)
    def migrated():
        if action=="restore" or not local(home/"channel.json").is_file():
            return False
        config=load(home/"channel.json")
        if "shared_selection" not in config:
            return False
        from malts_shared import key
        base, _, _, _ = _shared(path, tool, require_member=True)
        require(not config.get("active") and not config.get("previous")
                and config["shared_selection"]["owner"] == key(base), "SHARED_SELECTION_CHANGED")
        return True
    if action == "list":
        require(not apply and not slot and not expected_hash, "READ_ONLY")
        return inventory(home, shared=migrated())
    if not apply:
        return preview(home, action, slot, shared=migrated())
    require(idle_ok and expected_hash and os.name=="nt", "REVIEW_AND_IDLE_REQUIRED")
    require(local(home/"update.lock").is_file(), "CHANNEL_NOT_ESTABLISHED")
    with lock(home):
        check = preview(home, action, slot, shared=migrated())
        require(check["expected_hash"] == expected_hash, "PLAN_CHANGED")
        plan = check["plan"]
        origin, target = Path(plan["origin"]), Path(plan["target"])
        root = identity(local(tool))[0]
        _no_process_reference(origin)
        if action=="restore":
            _no_process_reference(target)
        idle(workspace(root,path))
        require(preview(home,action,slot,shared=migrated())==check,"PLAN_CHANGED")
        target.parent.mkdir(exist_ok=True)
        # Windows rename fails on a concurrent destination. The original absolute
        # paths are restored only when moved back. The pointer is never changed.
        os.rename(local(origin),local(target))
        try:
            valid = _tree(target,content=True) == (plan["bytes"],plan["tree"]) and not os.path.lexists(origin)
        except (OSError, Stop):
            valid = False
        return dict(status=("RETIRED" if action=="retire" else "RESTORED") if valid else "MOVED_REVIEW_REQUIRED",
                    slot=slot, bytes=plan["bytes"], writes_performed=True, freed_bytes=0, expected_hash=expected_hash)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["list","retire","restore","shared-list","migrate","unmigrate","retire-package","restore-package"])
    p.add_argument("--workspace", type=Path, required=True)
    p.add_argument("--tool-root", type=Path, default=Path.home()/".codex")
    p.add_argument("--slot")
    p.add_argument("--expected-hash")
    p.add_argument("--idle",action="store_true",dest="idle_ok")
    p.add_argument("--apply",action="store_true")
    try:
        args = vars(p.parse_args())
        args["path"],args["tool"] = args.pop("workspace"),args.pop("tool_root")
        result = manage(**args)
        print(json.dumps(result))
        return 4 if result["status"]=="MOVED_REVIEW_REQUIRED" else 0
    except (Stop, OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.SubprocessError) as exc:
        print(json.dumps(dict(status="BLOCKED", reason=str(exc) if isinstance(exc, Stop) else type(exc).__name__)))
        return 3


if __name__ == "__main__":
    sys.exit(main())
