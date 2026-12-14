"""Task entry. Installed v2.5+ shares a lifecycle. Standalone older checkouts retain isolation."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import time
import urllib.request
import urllib.error
import uuid
import zipfile
from contextlib import closing, contextmanager

REPO = "SssoGin/MALTS"
MAX_ZIP = 64 * 1024 * 1024
WEEK = 7 * 86400
HOSTS = {"codex": ".codex", "claude-code": ".claude", "opencode": ".config/opencode",
         "deepseek-harness": ".dsh", "antigravity": ".gemini/config", "qoder": ".qoder"}


class Stop(Exception):
    """A short non-sensitive status for the calling Agent."""


def require(ok, reason):
    if not ok:
        raise Stop(reason)


def local(p):
    p = Path(os.path.abspath(p))
    require(not str(p).startswith(("\\\\", "//")), "LOCAL_PATH_REQUIRED")
    for item in (p, *p.parents):
        if os.path.lexists(item):
            require(not item.is_symlink() and not getattr(item.lstat(), "st_file_attributes", 0) & 1024,
                    "LINK_REVIEW_REQUIRED")
    return p


def unique(pairs):
    result = {}
    for k, v in pairs:
        require(k not in result, "DUPLICATE_FIELD")
        result[k] = v
    return result


def load(p):
    require(local(p).stat().st_size < 8_388_608, "OVERSIZED_CONTROL")
    return json.loads(p.read_text("utf-8-sig"), object_pairs_hook=unique)


def save(p, value):
    local(p)
    tmp = p.with_name(uuid.uuid4().hex + ".tmp")
    with tmp.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(tmp, p)


def version(s):
    require(isinstance(s, str) and re.fullmatch(r"(?:0|[1-9]\d{0,4})(?:\.(?:0|[1-9]\d{0,4})){2}", s, re.ASCII),
            "UNSUPPORTED_VERSION")
    return tuple(map(int, s.split(".")))


def run(cmd, timeout=90):
    result = subprocess.run(list(map(str, cmd)), capture_output=True, timeout=timeout,
                            cwd=Path(sys.executable).parent, encoding="utf-8", errors="replace",
                            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1",
                                 "PYTHONPATH": "", "PYTHONNOUSERSITE": "1"})
    try:
        data = json.loads(result.stdout or result.stderr, object_pairs_hook=unique)
    except ValueError:
        raise Stop("CHILD_OUTPUT_INVALID") from None
    if result.returncode or data.get("decision") == "ERROR":
        reason = data.get("reason_code") or data.get("error_code") or data.get("status")
        raise Stop(reason if re.fullmatch("[A-Z_0-9]{2,90}", str(reason)) else "CHILD_FAILED")
    return data


def cli(py, root, script, *args, timeout=90):
    return run([py, "-B", "-E", "-s", "-X", "utf8", local(root / "tools" / script), *args], timeout)


def life(py, root, *args):
    return cli(py, root, "malts_lifecycle.py", *args, timeout=600)


def identity(tool):
    boot = local(tool / "MALTS_BOOT.md")
    require(boot.is_file(), "EXISTING_INSTALL_REQUIRED")
    roots = re.findall(r"^MALTS_ROOT: (.+)$", boot.read_text("utf-8-sig"), re.M)
    require(len(roots) == 1 and Path(roots[0]).is_absolute(), "BOOT_CONFLICT")
    root = local(roots[0])
    require(root.parent.name == "generations", "UNSUPPORTED_INSTALL_LAYOUT")
    discovery = life(sys.executable, root, "discover", "--tool-root", tool)
    require(discovery["status"] == "PASS" and Path(discovery["malts_root"]) == root and
            Path(discovery["lifecycle_root"]) == root.parent.parent, "DISCOVERY_CONFLICT")
    require(version(discovery["version"])[0] == 2, "V2_REQUIRED")
    return root, discovery["version"], discovery["artifact_sha256"]


def host_args(root, tool):
    base = root.parent.parent
    registry = load(base / "registry/installation_registry.json")
    selected = registry["selected_tools"]
    require(registry["lifecycle_state"] == "stable" and selected and set(selected) <= HOSTS.keys(),
            "INSTALLATION_REVIEW_REQUIRED")
    configured = {}
    ledger = base / "runtime/mcp/installation.json"
    py = Path(sys.executable)
    if ledger.is_file():
        record = load(ledger)
        require(record["state"] == "READY", "MCP_NOT_READY")
        for row in record["configurations"]:
            key = "claude-code" if row["host"] == "claude" else row["host"]
            path = local(row["tool_root"])
            require(configured.setdefault(key, path) == path, "HOST_CONFLICT")
        digest = hashlib.sha256((root / "tools/v2_mcp_requirements.txt").read_bytes()).hexdigest().upper()
        environment = base / "runtime/mcp" / ("env-" + digest[:12])
        require(record["requirements_sha256"] == digest and Path(record["environment"]) == environment,
                "MCP_ENVIRONMENT_CONFLICT")
        py = local(environment / "Scripts/python.exe")
    else:
        # Early v2 predates the shared MCP ledger. Preserve a custom Boot root.
        projection = load(tool / ".malts-v1-projection.json")
        require(projection["tool"] in selected and projection["generation_id"] == root.name and
                Path(projection["boot_path"]) == tool / "MALTS_BOOT.md", "PROJECTION_CONFLICT")
        configured[projection["tool"]] = tool
    if version(root.name.removeprefix("malts-v")) >= (2, 5, 0):
        require(set(configured) == set(selected) and ledger.is_file(), "HOST_LEDGER_INCOMPLETE")
    pairs = {k: configured.get(k, Path.home() / HOSTS[k]) for k in selected}
    require(tool in pairs.values(), "UNREGISTERED_TOOL")
    for t in set(pairs.values()) - {tool}:
        require(identity(t)[0] == root, "HOST_GENERATIONS_DIFFER")
    return py, ["--lifecycle-root", str(base)] + [
        x for name, path in pairs.items() for x in ("--tool-root", f"{name}={path}")]


def workspace(root, path):
    legacy = path / "runtime/workspace_control.json"
    if legacy.exists() and not (path / "runtime/v2_binding.json").exists():
        raise Stop("V2_REQUIRED")
    if (path / ".malts/management.json").exists():
        require(Path(load(path / ".malts/management.json")["workspace_root"]) == path, "OTHER_MACHINE_OR_MOVED")
    result = cli(sys.executable, root, "malts_v2.py", "workspace", "--workspace", path)
    require(result["decision"] in {"NATIVE_WORKSPACE", "ADOPTED_WORKSPACE"} and
            result.get("writes_performed") is False, "WORKSPACE_REVIEW_REQUIRED")
    require(not result.get("reconciliation_required") and not result.get("pending_migration_domains") and
            set(result.get("readiness_blockers", [])) <= {"ACTIVE_PHASE_MISSING", "PROJECT_DEFINITION_MISSING"},
            "GOVERNANCE_REVIEW_REQUIRED")
    # Early v2 CLIs omit counts and plan references. Compare the same Schema 69
    # facts on both sides, including identities rather than just totals.
    view = {k: result[k] for k in ("project_id", "epoch", "state_dir", "resource_root", "profile", "phase_ready")}
    phase = result["active_phase"]
    view["phase"] = (phase["phase_id"], phase["revision"]) if phase else None
    require(not phase or phase["plan_content_verified"] is True, "PLAN_UNVERIFIED")
    return view


# A controller may checkpoint a run and later cancel its task. Cancellation
# retains the paused run for history. It can also pause a live run by itself,
# so require an earlier explicit pause with no subsequent resume. The caller's
# idle check and independent operation, dispatch and recovery checks still apply.
_BLOCKING_RUN = """
    SELECT 1 FROM execution_run AS r
    WHERE r.state <> 'CLOSED' AND NOT EXISTS (
        SELECT 1 FROM task AS t
        JOIN checkpoint AS cp ON cp.run_id = r.run_id AND cp.checkpoint_id = r.checkpoint_id
        WHERE r.state = 'PAUSED' AND t.task_id = r.task_id AND t.revision = r.task_revision
          AND cp.task_revision = t.revision AND t.status = 'CANCELLED'
          AND EXISTS (SELECT 1 FROM audit WHERE task_id = t.task_id
                      AND revision = t.revision AND kind = 'TASK_CANCELLED')
          AND NOT EXISTS (SELECT 1 FROM execution_grant WHERE task_id = t.task_id AND revoked = 0)
          AND (SELECT kind FROM execution_audit WHERE subject_id = r.run_id
               AND kind IN ('RUN_OPENED', 'RUN_PAUSED', 'RUN_PAUSE_REQUESTED', 'RUN_RESUMED')
               ORDER BY sequence DESC LIMIT 1) = 'RUN_PAUSED'
    )"""


def idle(snapshot):
    db = local(Path(snapshot["state_dir"]) / "state.db")
    with closing(sqlite3.connect(db.as_uri() + "?mode=ro", uri=True, timeout=1)) as con:
        con.execute("BEGIN")
        require(con.execute("PRAGMA user_version").fetchone()[0] == 69, "SCHEMA_REVIEW_REQUIRED")
        for query in (_BLOCKING_RUN,
                      "SELECT 1 FROM operation WHERE state IN ('INTENT_RECORDED','UNKNOWN')",
                      "SELECT 1 FROM host_dispatch WHERE state='UNKNOWN' OR (launch_committed=1 AND coalesce(quiesced,0)=0)",
                      "SELECT 1 FROM task_effect_recovery"):
            require(con.execute(query + " LIMIT 1").fetchone() is None, "REGISTERED_WORK_PENDING")
        fingerprint = hashlib.sha256()
        for query in ("SELECT task_id,revision,status FROM task ORDER BY 1",
                      "SELECT task_id,task_revision,phase_id,phase_revision FROM phase_task ORDER BY 1,2,3,4",
                      "SELECT task_id,task_revision,predecessor_id,predecessor_revision FROM dependency ORDER BY 1,2,3,4",
                      "SELECT phase_id,revision,plan_sha256 FROM phase_revision ORDER BY 1,2"):
            fingerprint.update(query.encode())
            for row in con.execute(query):
                fingerprint.update(json.dumps(row).encode())
        return fingerprint.hexdigest()


class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        from urllib.parse import urlsplit
        url = urlsplit(newurl)
        require(url.scheme == "https" and url.hostname in {"github.com", "release-assets.githubusercontent.com",
                "objects.githubusercontent.com"} and url.username is None and url.port in (None, 443),
                "UNEXPECTED_REDIRECT")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url, limit, timeout):
    req = urllib.request.Request(url, headers={"User-Agent": "MALTS-Team-Update"})
    with urllib.request.build_opener(Redirect).open(req, timeout=timeout) as response:
        require(response.status == 200, "HTTP_STATUS")
        body = response.read(limit + 1)
        require(0 < len(body) <= limit, "DOWNLOAD_SIZE")
        return body


def stable(pin=None):
    endpoint = "tags/v" + pin if pin else "latest"
    route = f"repos/{REPO}/releases/{endpoint}"
    try:
        data = json.loads(fetch(f"https://api.github.com/{route}", 1048576, 4), object_pairs_hook=unique)
    except urllib.error.HTTPError as exc:
        # Shared corporate gateways can exhaust anonymous GitHub quotas.
        gh = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "GitHub CLI/gh.exe"
        if exc.code not in (403, 429) or not gh.is_file():
            raise
        data = run([local(gh), "api", "--hostname", "github.com", route], timeout=8)
    tag = data["tag_name"]
    v = tag.removeprefix("v")
    version(v)
    require(not data["draft"] and not data["prerelease"] and tag == "v" + v and (not pin or pin == v)
            and len(data["assets"]) == 1, "STABLE_RELEASE_REQUIRED")
    a = data["assets"][0]
    url = f"https://github.com/{REPO}/releases/download/{tag}/MALTS-{v}.zip"
    require(a["name"] == f"MALTS-{v}.zip" and a["browser_download_url"] == url and a["state"] == "uploaded"
            and 0 < a["size"] <= MAX_ZIP and re.fullmatch("sha256:[0-9a-f]{64}", a["digest"] or ""),
            "ASSET_IDENTITY_REQUIRED")
    return dict(version=v, sha256=a["digest"][7:], url=url, size=a["size"])


def stage(meta, folder, *, cache=None):
    v = meta["version"]
    version(v)
    archive = local((cache or folder) / f"MALTS-{v}.zip")
    if cache and archive.exists():
        require(archive.stat().st_size == meta["size"] <= MAX_ZIP and archive.stat().st_nlink == 1,
                "ZIP_HASH_MISMATCH")
        raw = archive.read_bytes()
    else:
        raw = fetch(meta["url"], MAX_ZIP, 30)
    require(len(raw) == meta["size"] and hashlib.sha256(raw).hexdigest() == meta["sha256"], "ZIP_HASH_MISMATCH")
    if not archive.exists():
        incoming = archive.with_name(uuid.uuid4().hex + ".part")
        with incoming.open("xb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.rename(incoming, archive)
    sub = f"MALTS-{v}/lifecycle_artifact/payload/scripts/Verify-MALTSBootstrap.ps1"
    bootstrap = folder / "verify.ps1"
    import io
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        require(z.namelist().count(sub) == 1 and z.getinfo(sub).file_size <= 1048576 and
                sum(i.file_size for i in z.infolist()) <= 256 * 1024 * 1024, "UNEXPECTED_ARCHIVE")
        receipt = local(cache / "verified.json") if cache else None
        if receipt and receipt.exists():
            return checked_extraction(cache, meta, z, load(receipt))
        require(all(len(str(folder / ".mb-12345678" / i.filename)) <= 259 for i in z.infolist()),
                "EXTRACTION_PATH_TOO_LONG")
        with bootstrap.open("xb") as f:
            f.write(z.read(sub))
    release = folder / f"MALTS-{v}"
    pwsh = shutil.which("pwsh.exe", path=os.environ["PATH"])
    require(pwsh, "POWERSHELL_CORE_REQUIRED")
    # Older v2 bootstraps only return the digest. Newer ones check the bytes
    # again before extraction so a replacement on disk cannot be staged.
    pinned = ["-ExpectedArchiveSha256", meta["sha256"]] if version(v) >= (2, 3, 0) else []
    checked = run([pwsh, "-NoProfile", "-NonInteractive", "-File", bootstrap,
                   "-ArchivePath", archive, "-ExtractOutput", release, *pinned, "-Apply"])
    manifest = load(release / "release_manifest.json")
    require(checked["status"] == "PASS" and checked["archive_sha256"].lower() == meta["sha256"] and
            checked["bootstrap_version"] == manifest["version"] == v and manifest["release_state"] == "release-ready",
            "RELEASE_VERIFICATION_REQUIRED")
    if receipt:
        require(folder.parent == cache and re.fullmatch("[a-f0-9]{8}", folder.name), "CACHE_LAYOUT_REVIEW")
        save(receipt, dict(path=folder.name, sha256=meta["sha256"], version=v))
    return release


def checked_extraction(cache, meta, archive, receipt):
    """An earlier extraction is reusable only if it still matches the entire verified ZIP."""
    v = meta["version"]
    require(receipt.get("sha256") == meta["sha256"] and receipt.get("version") == v
            and re.fullmatch("[a-f0-9]{8}", receipt["path"]), "CACHE_LAYOUT_REVIEW")
    folder = local(cache / receipt["path"])
    release = local(folder / f"MALTS-{v}")
    entries = [i for i in archive.infolist() if not i.is_dir()]
    expected = {i.filename:i for i in entries}
    require(len(expected) == len(entries), "UNEXPECTED_ARCHIVE")
    pending = [release]
    while pending:
        for item in pending.pop().iterdir():
            path = local(item)
            if path.is_dir():
                pending.append(path)
                continue
            info = expected.pop(path.relative_to(folder).as_posix(), None)
            require(info is not None and path.is_file() and path.stat().st_nlink == 1
                    and path.stat().st_size == info.file_size and path.read_bytes() == archive.read(info),
                    "CACHE_CONTENT_CHANGED")
    require(not expected and load(release / "release_manifest.json")["release_state"] == "release-ready",
            "CACHE_CONTENT_CHANGED")
    return release


def policy(plan, target, hosts):
    c, e = plan["plan_contract"], plan["execution_context"]
    require(c["operation"] == e["operation"] == "update" and e["target_version"] == target and
            c["disposition"] == "EXECUTE" and not c["expected_cleanup"] and
            e["tool_roots"] == dict(x.split("=", 1) for x in hosts[3::2]) and
            all((item["classification"], item["decision"]) in {("U0", "replace"), ("U1", "merge")}
                for item in c["user_modifications"]) and
            all(a["kind"] in {"verify", "copy", "merge", "activate", "create"} for a in c["actions"]) and
            [a["action_id"] for a in c["actions"] if a["destructive"]] == ["ACT-ACTIVATE"],
            "PLAN_REVIEW_REQUIRED")
    return c["plan_hash"]


def snapshots(root, paths):
    result = {}
    for path in paths:
        snap = workspace(root, path)
        snap["fingerprint"] = idle(snap)
        result[str(path)] = snap
    return result


def apply_release(root, tool, paths, release, target, folder, state, *, binding=None):
    candidate = release / "lifecycle_artifact/payload"
    py, hosts = host_args(root, tool)
    require(life(py, root, "doctor", *hosts)["status"] == "HEALTHY", "DOCTOR_REVIEW")
    before = snapshots(root, paths)
    if binding:
        require(before == binding[1], "WORKSPACE_CHANGED")
    require(load(candidate / "runtime/v2_runtime_contract.json") == load(root / "runtime/v2_runtime_contract.json"),
            "RUNTIME_CONTRACT_CHANGED")
    require(snapshots(candidate, paths) == before, "WORKSPACE_DRIFT")
    plan_path = folder / "update.json"
    args = ["plan", "--operation", "update", "--release-root", release, *hosts]
    for p in paths:
        args += ["--workspace", p]
    prepared = life(py, candidate, *args, "--out", plan_path, "--apply")
    review = load(plan_path)
    digest = policy(review, target, hosts)
    require(prepared["status"] == "PASS" and digest == prepared["plan_hash"], "PLAN_HASH_CONFLICT")
    require(identity(tool)[0] == root and snapshots(root, paths) == before, "PRECONDITION_CHANGED")
    marker = state / "pending.json"
    intent = dict(pending=True, plan=str(plan_path), hash=digest, version=target)
    if binding:
        from malts_shared import key, key_of_policy
        config = binding[0]
        require(load(state / "projects.json") == config and
                Path(review["execution_context"]["lifecycle_root"]) == root.parent.parent,
                "SHARED_POLICY_CHANGED")
        intent.update(operation=review["plan_contract"]["operation_id"], policy=key_of_policy(config),
                      previous=root.name.removeprefix("malts-v"),
                      guards={key(Path(p)): s["fingerprint"] for p, s in before.items()})
    prior = load(marker) if marker.exists() else None
    require(not prior or prior.get("pending") is False, "REVIEW_ORIGINAL_TRANSACTION")
    save(marker, intent)
    try:
        outcome = life(py, candidate, "execute", "--plan", plan_path, "--expected-plan-hash", digest, "--apply")
    except Stop as exc:
        # Only this error is issued before a lifecycle transaction exists, inside the mutex.
        if binding and str(exc) == "TX_SHARED_PRECONDITION":
            save(marker, prior if prior is not None else dict(pending=False, rejected=digest))
            raise Stop("WORKSPACE_CHANGED") from exc
        raise
    current, v, artifact = identity(tool)
    manifest = load(release / "lifecycle_artifact/generation_manifest.json")
    require(outcome["status"] == "PASS" and v == target and artifact == manifest["artifact_sha256"],
            "ACTIVATION_REVIEW")
    post_py, post_hosts = host_args(current, tool)
    require(life(post_py, current, "doctor", *post_hosts)["status"] == "HEALTHY" and
            snapshots(current, paths) == before, "POSTCHECK_REVIEW")
    save(marker, {**intent, "pending": False, "last_plan": str(plan_path), "version": v})
    return {"status": "UPDATED", "version": v, "rediscover": True, "reload_stale_hosts": True}


@contextmanager
def lock(folder, *, wait_ms=0):
    """Wait only for the selection lock. Never retry the body or a transaction."""
    import msvcrt
    import errno
    require(type(wait_ms) is int and 0 <= wait_ms <= 2000, "INVALID_LOCK_BUDGET")
    with local(folder / "update.lock").open("a+b") as f:
        f.seek(0)
        deadline = time.monotonic() + wait_ms / 1000
        delay = 0.01
        while True:
            try:
                msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
                break
            except OSError as exc:
                remaining = deadline - time.monotonic()
                if exc.errno not in {errno.EACCES, errno.EAGAIN, errno.EDEADLK} or remaining <= 0:
                    raise Stop("BUSY_RETRY_ENTRY") from None
                time.sleep(min(remaining, delay))
                delay = min(0.08, delay * 2)
        try:
            yield
        finally:
            msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)


def clock_valid(cache, now):
    start, end = cache.get("checked"), cache.get("next")
    return type(start) is int and type(end) is int and 0 < start <= now < end <= start + WEEK


def project_home(path):
    key = hashlib.sha256(os.path.normcase(str(path)).encode()).hexdigest()[:16]
    home = local(Path(os.environ["LOCALAPPDATA"]) / "MALTS/projects" / key)
    require(not home.is_relative_to(path) and not path.is_relative_to(home), "CACHE_INSIDE_WORKSPACE")
    return home


def slot_record(record):
    require(isinstance(record, dict) and set(record) == {"slot", "version", "artifact"}
            and isinstance(record["slot"], str) and re.fullmatch("[a-f0-9]{12}", record["slot"])
            and isinstance(record["artifact"], str) and re.fullmatch("[A-Fa-f0-9]{64}", record["artifact"])
            and version(record["version"])[0] == 2, "INVALID_SLOT")
    return record


def slot_records(state):
    require(isinstance(state, dict) and state.get("mode") in {None, "pause", "hold", "resume"}
            and isinstance(state.get("history", []), list), "CHANNEL_REVIEW")
    entries = {}
    for label, records in (("active", [state.get("active")]), ("previous", [state.get("previous")]),
                           ("history", state.get("history", []))):
        for row in records:
            if row is None and label != "history":
                continue
            key = slot_record(row)["slot"]
            require(key not in entries, "DUPLICATE_SLOT")
            entries[key] = (label, row)
    return entries


def _digest(raw):
    return hashlib.sha256(raw).hexdigest().upper()


def verify_slot(folder, record, *, archived=False):
    """Check an isolated CLI against the recorded package before executing any of it."""
    v, artifact = record["version"], record["artifact"]
    require(folder.name == record["slot"], "INVALID_SLOT")
    original = folder.parent.parent / folder.name if archived else folder
    gen = Path("life/generations") / ("malts-v" + v)
    root = local(folder / gen)
    boot = local(folder / "host/MALTS_BOOT.md").read_text("utf-8-sig")
    roots = re.findall(r"^MALTS_ROOT: (.+)$", boot, re.M)
    require(len(roots) == 1 and Path(roots[0]) == original / gen, "PROFILE_REVIEW")
    active = load(folder / "life/registry/active_generation.json")
    reg = load(folder / "life/registry/installation_registry.json")
    selected = [r for r in reg["generations"] if r["state"] == "active"]
    require(reg["lifecycle_state"] == "stable" and len(selected) == 1
            and reg["active_generation_id"] == active["generation_id"] == gen.name
            and Path(active["root"]) == original / gen and active["version"] == v
            and active["artifact_sha256"] == artifact and all(selected[0][k] == active[k]
                for k in ("generation_id", "version", "root", "artifact_sha256", "generation_manifest_sha256")),
            "PROFILE_REVIEW")
    manifest = local(root / "generation_manifest.json")
    inventory = local(folder / ("MALTS-" + v) / "lifecycle_artifact/package_inventory.json")
    require(_digest(manifest.read_bytes()) == active["generation_manifest_sha256"]
            and inventory.stat().st_size < 8388608, "PROFILE_MANIFEST_CHANGED")
    raw = inventory.read_bytes()
    info = load(manifest)
    binding = dict(algorithm="MALTS-IMMUTABLE-ARTIFACT-v1", version=v, package_inventory_sha256=_digest(raw),
                   package_tree_sha256=info["package_tree_sha256"])
    require(info["artifact_sha256"] == artifact and info["version"] == v
            and _digest(json.dumps(binding, sort_keys=True, separators=(",", ":")).encode()) == artifact,
            "PROFILE_MANIFEST_CHANGED")
    files = json.loads(raw, object_pairs_hook=unique)["files"]
    expected = {item["path"][8:]: item for item in files if item["path"].startswith("payload/")}
    require({"VERSION", "tools/malts_lifecycle.py", "tools/malts_v2.py"} <= expected.keys(), "PROFILE_INCOMPLETE")
    # Walk actual local names. Never resolve a file path supplied by the inventory.
    def visit(directory):
        with os.scandir(directory) as scan:
            for item in scan:
                stat = item.stat(follow_symlinks=False)
                require(not item.is_symlink() and not getattr(stat, "st_file_attributes", 0) & 1024, "PROFILE_LINK")
                p = Path(item.path)
                if item.is_dir(follow_symlinks=False):
                    visit(p)
                    continue
                key = p.relative_to(root).as_posix()
                row = expected.pop(key, None)
                if row:
                    require(stat.st_size == row["bytes"] and _digest(p.read_bytes()) == row["sha256"], "PROFILE_CORRUPT")
                elif key not in {"generation_manifest.json", "artifact_identity.json", "release_identity.json"}:
                    require(p.suffix == ".pyc" and p.parent.name == "__pycache__", "PROFILE_EXTRA_FILE")
    visit(root)
    require(not expected, "PROFILE_INCOMPLETE")
    return folder / "host"


def seed_environment(source, candidate, lifecycle):
    """Reuse the same local interpreter's managed dependencies, never a workspace venv."""
    digest = hashlib.sha256((candidate / "tools/v2_mcp_requirements.txt").read_bytes()).hexdigest().upper()
    env = local(source.parent.parent / "runtime/mcp" / ("env-" + digest[:12]))
    marker = env / ".malts-mcp-environment.json"
    if not marker.is_file() or load(marker).get("state") != "READY" or load(marker).get("requirements_sha256") != digest:
        return False
    # No script entry points from the source environment are used. The lifecycle
    # checks pinned versions, imports and a cold protocol connection before activation.
    dst = local(lifecycle / "runtime/mcp" / env.name)
    def exclude(folder, names):
        for name in names:
            local(Path(folder) / name)
        return shutil.ignore_patterns("__pycache__", "*.pyc")(folder, names)
    shutil.copytree(env, dst, ignore=exclude)
    return True


def project_install(source, path, release, folder, target, before):
    candidate = release / "lifecycle_artifact/payload"
    require(load(candidate / "runtime/v2_runtime_contract.json") == load(source / "runtime/v2_runtime_contract.json"),
            "RUNTIME_CONTRACT_CHANGED")
    require(snapshots(candidate, [path]) == before, "WORKSPACE_DRIFT")
    # A private CLI profile. No real editor, user settings or shared installation is targeted.
    tool, base = folder / "host", folder / "life"
    tool.mkdir()
    seed_environment(source, candidate, base)
    args = ["--lifecycle-root", str(base), "--tool-root", "codex=" + str(tool)]
    plan = folder / "install.json"
    result = life(sys.executable, candidate, "plan", "--operation", "install", "--release-root", release,
                  *args, "--out", plan, "--apply")
    data = load(plan)
    c, e = data["plan_contract"], data["execution_context"]
    require(result["status"] == "PASS" and result["plan_hash"] == c["plan_hash"] and
            c["operation"] == e["operation"] == "install" and c["disposition"] == "EXECUTE" and
            e["target_version"] == target and Path(e["lifecycle_root"]) == base and
            e["tool_roots"] == {"codex": str(tool)} and not c["expected_cleanup"] and
            all(not a["destructive"] and a["kind"] in {"verify", "copy", "merge", "activate", "create"}
                for a in c["actions"]), "PLAN_REVIEW_REQUIRED")
    require(snapshots(source, [path]) == before, "PRECONDITION_CHANGED")
    result = life(sys.executable, candidate, "execute", "--plan", plan, "--expected-plan-hash",
                  c["plan_hash"], "--apply")
    current, v, artifact = identity(tool)
    require(result["status"] == "PASS" and v == target and
            artifact == load(release / "lifecycle_artifact/generation_manifest.json")["artifact_sha256"] and
            snapshots(current, [path]) == before, "POSTCHECK_REVIEW")
    return dict(slot=folder.name, version=v, artifact=artifact)


def weekly_release(home, root):
    # All project entries on the same installation share a metadata lookup.
    key = hashlib.sha256(os.path.normcase(str(root.parent.parent)).encode()).hexdigest()[:16]
    folder = local(home.parent / ("feed-" + key))
    folder.mkdir(exist_ok=True)
    with lock(folder):
        f = folder / "stable.json"
        now = int(time.time())
        previous = load(f) if f.exists() else {}
        if clock_valid(previous, now):
            meta = previous.get("release")
            require(meta, "FEED_BACKOFF")
        else:
            try:
                meta = stable()
            except Exception:
                save(f, dict(checked=now, next=now+3600))
                raise
            save(f, dict(checked=now, next=now+WEEK, release=meta))
        v = meta["version"]
        version(v)
        require(meta.get("url") == f"https://github.com/{REPO}/releases/download/v{v}/MALTS-{v}.zip" and
                re.fullmatch("[a-f0-9]{64}", meta.get("sha256", "")) and 0 < meta.get("size", 0) <= MAX_ZIP,
                "ASSET_IDENTITY_REQUIRED")
        return meta, load(f)["next"]


def relative_file(base, value):
    """Project data may refer only to plain descendants of its checkout."""
    require(isinstance(value, str) and 0 < len(value) <= 480, "INVALID_PROJECT_PATH")
    parts = value.split("/")
    for part in parts:
        require(part and not part.endswith((".", " ")) and part == part.strip()
                and not re.search(r'[\\:*?"<>|\x00-\x1f]', part)
                and not Path(part).is_reserved(), "INVALID_PROJECT_PATH")
    result = local(base.joinpath(*parts))
    require(result != base and result.is_relative_to(base), "INVALID_PROJECT_PATH")
    return result


def read_profile(path):
    require(local(path).is_file() and path.stat().st_size <= 16384, "INVALID_PROJECT_PROFILE")
    obj = load(path)
    require(isinstance(obj, dict), "INVALID_PROJECT_PROFILE")
    return obj


def locate(path):
    """Resolve a trusted data-only team profile, never enumerate member folders."""
    path = local(path)
    require(path.is_dir(), "WORKSPACE_NOT_FOUND")
    for base in (path, *path.parents):
        f = base / "MALTS/project.json"
        if not os.path.lexists(f):
            continue
        profile = read_profile(f)
        require(set(profile) <= {"schema", "id", "members", "context_manifest"}
                and profile.get("schema") == "malts.project/v1" and isinstance(profile.get("id"), str)
                and re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,63}", profile["id"]), "INVALID_PROJECT_PROFILE")
        members = relative_file(base, profile.get("members"))
        require(path.is_relative_to(members) and path != members, "MEMBER_WORKSPACE_REQUIRED")
        selected = local(members / path.relative_to(members).parts[0])
        require(selected.is_dir(), "WORKSPACE_NOT_FOUND")
        for item in (path, *path.parents):
            if item == selected:
                break
            require(not any((item / n).exists() for n in (".malts/native.json", "runtime/v2_binding.json",
                        ".malts/management.json")), "NESTED_WORKSPACE_REVIEW")
        info = local(selected / ".malts/management.json")
        if info.exists():
            require(Path(load(info)["workspace_root"]) == selected, "OTHER_MACHINE_OR_MOVED")
        native = local(selected / ".malts/native.json")
        if native.is_file():
            data = load(native)
            require(data["format"] == "malts.v2.native-location" and
                    Path(data["state_dir"]) == selected / ".malts/state", "OTHER_MACHINE_OR_MOVED")
        else:
            require(local(selected / "runtime/v2_binding.json").is_file() or
                    local(selected / "state.db").is_file(), "EXISTING_V2_WORKSPACE_REQUIRED")
        result = {"profile": profile["id"], "workspace": str(selected)}
        if "context_manifest" in profile:
            manifest = relative_file(base, profile["context_manifest"])
            if manifest.exists():
                target = relative_file(base, read_profile(manifest).get("project_file"))
                if target.is_file():
                    result["project_file"] = target.relative_to(base).as_posix()
                else:
                    result["context"] = "PROJECT_FILE_MISSING"
            else:
                result["context"] = "CONTEXT_MANIFEST_MISSING"
        return selected, result
    return path, {}


def project_entry(path, tool, idle_ok, command="project", *, pin=None, mcp=None):
    """Resolve only the original host. A checkout script cannot opt itself into global writes."""
    info = path / ".malts/management.json"
    if info.exists() and command != "forget":
        require(Path(load(info)["workspace_root"]) == path, "OTHER_MACHINE_OR_MOVED")
    require(command == "forget" or (path / ".malts/native.json").is_file() or (path / "runtime/v2_binding.json").is_file()
            or (path / "state.db").is_file(), "EXISTING_V2_WORKSPACE_REQUIRED")
    boot = local(tool / "MALTS_BOOT.md")
    roots = re.findall(r"^MALTS_ROOT: (.+)$", boot.read_text("utf-8-sig"), re.M)
    require(len(roots) == 1 and Path(roots[0]).is_absolute(), "BOOT_CONFLICT")
    root = local(roots[0])
    installed = root.name.removeprefix("malts-v")
    require(version(installed)[0] == 2, "V2_REQUIRED")
    if version(installed) >= (2, 5, 0):
        require(Path(__file__).absolute() == local(root / "tools/malts_team.py"), "USE_ORIGINAL_INSTALL")
        if __name__ == "__main__":
            sys.path.insert(0, str(root / "tools"))
            sys.modules["malts_team"] = sys.modules[__name__]
        from malts_shared import enter
        return enter(path, tool, idle_ok, command, pin, mcp)
    require(not pin and command in {"project", "pause", "hold", "resume"}, "SHARED_INSTALL_REQUIRED")
    home = project_home(path)
    home.mkdir(exist_ok=True, parents=True)
    with lock(home):
        f = home / "channel.json"
        state = load(f) if f.exists() else {}
        slot_records(state)
        now = int(time.time())
        active = state.get("active")
        selected, v = tool, installed
        choice = None
        recovery = None
        if active and version(active["version"]) > version(installed):
            for record in (active, state.get("previous")):
                if not record or version(record["version"]) <= version(installed):
                    continue
                try:
                    selected = verify_slot(home / record["slot"], record)
                except (Stop, OSError, KeyError, ValueError, TypeError, AttributeError, RecursionError):
                    recovery = "RECOVERED_BASE"
                    continue
                v, choice = record["version"], record
                if recovery:
                    recovery = "RECOVERED_PREVIOUS"
                break
        if recovery:
            usable, actual, digest = identity(selected)
            require(actual == v and (choice is None or digest == choice["artifact"]), "DISCOVERY_CONFLICT")
            workspace(usable, path)
        def reply(status):
            result = dict(status=status, version=v)
            if selected != tool:
                result["tool_root"] = str(selected)
            return result
        if command in {"pause", "resume", "hold"}:
            state.update(mode=command, next=0)
            save(f, state)
            return reply(command.upper())
        if state.get("mode") in {"pause", "hold"}:
            return reply(recovery or state["mode"].upper())
        if recovery and (not idle_ok or (clock_valid(state, now) and state.get("status", "").startswith("DEFERRED_"))):
            return reply(recovery)
        if not recovery and clock_valid(state, now) and state.get("boot") == str(root):
            return reply(state["status"])
        if not idle_ok:
            return reply("DEFER_UNTIL_IDLE")
        source, actual, artifact = identity(selected)
        require(actual == v and (selected == tool or artifact == choice["artifact"]), "DISCOVERY_CONFLICT")
        workspace(source, path)
        delay = WEEK
        updated = None
        try:
            meta, expires = weekly_release(home, root)
            delay = expires - now
            target = meta["version"]
            require(version(target)[0] == 2, "MAJOR_REVIEW_REQUIRED")
            status = "CURRENT" if v == target else "AHEAD_NO_DOWNGRADE"
            if recovery:
                require(version(target) >= version(active["version"]), "DAMAGED_SLOT_REVIEW")
            if version(target) > version(v):
                before = snapshots(source, [path])
                folder = home / uuid.uuid4().hex[:12]
                folder.mkdir()
                attempt = folder / "attempt.json"
                def mark(phase):
                    save(attempt, dict(phase=phase, slot=folder.name, target=target, workspace_key=home.name))
                mark("STAGING")
                release = stage(meta, folder)
                mark("INSTALLING")
                fresh = project_install(source, path, release, folder, target, before)
                require(slot_record(fresh)["version"] == target, "DISCOVERY_CONFLICT")
                new_tool = verify_slot(folder, fresh)
                require(identity(new_tool)[1:] == (target, fresh["artifact"])
                        and snapshots(source, [path]) == before, "PRECONDITION_CHANGED")
                mark("VERIFIED")
                keep = choice or (None if recovery else active)
                history = state.get("history", []) + [
                    row for row in (active, state.get("previous")) if row and row != keep]
                updated = dict(previous=keep, active=fresh, history=history)
                status = "UPDATED"
        except Exception as err:
            # Each attempt has its own slot. Never replay a partially written install.
            status = "DEFERRED_" + (str(err) if isinstance(err, Stop) else type(err).__name__)
            delay = 3600
        # The feed clock starts after discovery. Keep a valid seven-day
        # interval even when the two operations cross a wall-clock second.
        start = now if status.startswith("DEFERRED_") else expires - WEEK
        state.update(checked=start, next=now+delay, boot=str(root), status="CURRENT" if status == "UPDATED" else status)
        try:
            save(f, {**state, **(updated or {})})
        except OSError:
            return reply("DEFERRED_CHANNEL_WRITE")
        if updated:
            selected, v = new_tool, target
        return reply(status)


def board(path, tool, task_id):
    root, v, _ = identity(tool)
    view = workspace(root, path)
    args = ["--state-dir", view["state_dir"]]
    queue = cli(sys.executable, root, "malts_v2.py", "task-queue", *args, "--project-id", view["project_id"])
    tasks = queue["tasks"]
    counts = {}
    for task in tasks:
        key = task["state"]
        counts[key] = counts.get(key, 0) + 1
    result = dict(version=v, project=view["project_id"], phase=view["phase"], queue_counts=counts,
                  queue=[{k: t[k] for k in ("task_id", "revision", "state")} for t in tasks[:12]],
                  writes_performed=False, scope="queue page only")
    if task_id:
        ctx = cli(sys.executable, root, "malts_v2.py", "context", *args, "--task-id", task_id)
        task = ctx["task"]
        result["task"] = {k:task.get(k) for k in ("task_id", "revision", "status", "effect_recovery", "host_recovery")}
        result["phase_binding"] = ctx.get("phase_binding")
        result["recovery"] = ctx.get("recovery_guidance")
        result["verification"] = task.get("completion_evidence")
        if task["status"] == "COMPLETED":
            result["verification"] = cli(sys.executable, root, "malts_v2.py", "task-verify", *args, "--task-id", task_id)
    return result


def tick(args):
    tool = local(args.tool_root)
    path = local(args.workspace)
    require(path.is_dir() or (args.command == "forget" and not path.exists()), "WORKSPACE_NOT_FOUND")
    if args.command in {"locate", "project", "board", "pause", "resume", "hold", "inspect", "forget",
                        "pause-all", "resume-all", "rollback"}:
        path, route = locate(path) if path.exists() else (path, {})
        if args.command == "locate":
            return dict(status="LOCATED" if route else "NO_PROFILE", writes_performed=False, **route)
        if args.command != "board":
            mcp = ((args.mcp_version, getattr(args, "mcp_artifact", None))
                   if getattr(args, "mcp_version", None) else None)
            if (args.command == "hold" and getattr(args, "pin", None)) or mcp:
                return {**project_entry(path, tool, args.idle, args.command, pin=getattr(args, "pin", None), mcp=mcp), **route}
            return {**project_entry(path, tool, args.idle, args.command), **route}
    if args.command == "board":
        return board(path, tool, args.task_id)
    if args.command == "enter":
        # No Python subprocess, database open or network on the ordinary cached path.
        home = Path(os.environ["LOCALAPPDATA"]) / "MALTS/team-v1"
        if not home.is_dir():
            return {"status": "NOT_ENROLLED"}
        boot = local(tool / "MALTS_BOOT.md")
        roots = re.findall(r"^MALTS_ROOT: (.+)$", boot.read_text("utf-8-sig"), re.M)
        require(len(roots) == 1, "BOOT_CONFLICT")
        root = local(roots[0])
        v = root.name.removeprefix("malts-v")
        artifact = load(root.parent.parent / "registry/active_generation.json")["artifact_sha256"]
    else:
        root, v, artifact = identity(tool)
    key = hashlib.sha256(os.path.normcase(str(root.parent.parent)).encode()).hexdigest()[:16]
    state = local(Path(os.environ["LOCALAPPDATA"]) / "MALTS" / "team-v1" / key)
    settings = state / "enrollment.json"
    info = dict(version=v)
    if version(v) >= (2, 5, 0) and args.command in {"enable", "enter", "now"}:
        raise Stop("USE_SHARED_PROJECT_ENTRY")
    if args.command == "status":
        snapshot = workspace(root, path)
        idle(snapshot)
        return dict(status="VERIFIED", profile=snapshot["profile"], phase_ready=snapshot["phase_ready"],
                    enrolled=settings.exists() and path in map(Path, load(settings)["paths"]), **info)
    if not settings.exists() and args.command != "enable":
        return dict(status="NOT_ENROLLED", **info)
    require(not state.is_relative_to(path), "CACHE_INSIDE_WORKSPACE")
    state.mkdir(exist_ok=True, parents=True)
    with lock(state):
        cfg = load(settings) if settings.exists() else {"paths": [], "pin": None}
        paths = [local(p) for p in cfg["paths"]]
        if args.command == "disable":
            paths = [p for p in paths if p != path]
            save(settings, dict(paths=list(map(str, paths)), pin=cfg["pin"]))
            return dict(status="DISABLED", **info)
        if args.command == "enable":
            workspace(root, path)
            if path not in paths:
                paths.append(path)
            if args.pin:
                version(args.pin)
            pin = args.pin if args.pin or args.stable else cfg["pin"]
            save(settings, dict(paths=list(map(str, paths)), pin=pin))
            cfg["pin"] = pin
            return dict(status="ENABLED", channel=pin or "stable", **info)
        if path not in paths:
            return dict(status="NOT_ENROLLED", **info)
        marker = state / "pending.json"
        require(not marker.exists() or load(marker).get("pending") is False, "REVIEW_ORIGINAL_TRANSACTION")
        clock = state / "check.json"
        now = int(time.time())
        cache = load(clock) if clock.exists() else {}
        binding = [v, artifact, cfg["pin"]]
        if (args.command == "enter" and cache.get("binding") == binding and clock_valid(cache, now)):
            return dict(status=cache["status"], cached=True, **info)
        if not args.idle:
            return dict(status="DEFER_UNTIL_IDLE", **info)
        require(identity(tool) == (root, v, artifact), "DISCOVERY_CONFLICT")
        def record(status, delay):
            save(clock, dict(status=status, checked=now, next=now+delay, binding=binding))
            return dict(status=status, **info)
        try:
            meta = stable(cfg["pin"])
            target = meta["version"]
            if version(target) <= version(v):
                return record("CURRENT" if target == v else "AHEAD_NO_DOWNGRADE", WEEK)
            require(version(target)[0] == version(v)[0], "MAJOR_REVIEW_REQUIRED")
            snapshots(root, paths)
            folder = state / (target + "-" + uuid.uuid4().hex[:10])
            folder.mkdir()
            release = stage(meta, folder)
            result = apply_release(root, tool, paths, release, target, folder, state)
            _, new_v, new_artifact = identity(tool)
            binding = [new_v, new_artifact, cfg["pin"]]
            save(clock, dict(status="CURRENT", checked=now, next=now+WEEK, binding=binding))
            return result
        except Exception as err:
            if marker.exists() and load(marker).get("pending") is not False:
                raise Stop("REVIEW_ORIGINAL_TRANSACTION") from err
            reason = str(err) if isinstance(err, Stop) else type(err).__name__
            return record("DEFERRED_" + reason, 3600)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["status", "enable", "disable", "enter", "now", "project", "board", "pause", "resume", "hold", "locate",
                                             "inspect", "pause-all", "resume-all", "rollback", "forget"])
    parser.add_argument("--mcp-version", help="Version actually reported by the running MCP")
    parser.add_argument("--mcp-artifact", help="Artifact SHA-256 reported by the running MCP")
    parser.add_argument("--task-id", help="Include verification and recovery in a read-only board")
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--tool-root", type=Path, default=Path.home() / ".codex")
    channel = parser.add_mutually_exclusive_group()
    channel.add_argument("--pin", help="Select an installed version for this workspace with hold")
    channel.add_argument("--stable", action="store_true", help="Resume stable updates")
    parser.add_argument("--idle", action="store_true", help="Caller has checked related writers and update scope")
    args = parser.parse_args()
    if args.task_id and args.command != "board":
        parser.error("Task ID requires board")
    if (args.pin and args.command not in {"enable", "hold"}) or (args.stable and args.command != "enable"):
        parser.error("A local project pin needs hold. Legacy channels use enable.")
    if args.mcp_artifact and not args.mcp_version:
        parser.error("Supply the loaded MCP version with its artifact")
    try:
        result = tick(args)
        print(json.dumps(result))
        return 0
    except Exception as err:
        print(json.dumps(dict(status="BLOCKED", reason=str(err) if isinstance(err, Stop) else type(err).__name__)))
        return 3


if __name__ == "__main__":
    sys.exit(main())
