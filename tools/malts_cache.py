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
                        require, slot_records, verify_slot, workspace)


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


def inventory(home):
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
    if (not any(r["reference"]=="active" for r in live)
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


def preview(home, action, slot):
    require(action in {"retire","restore"} and re.fullmatch("[0-9a-f]{12}", slot or ""), "INVALID_REQUEST")
    result = inventory(home)
    matches = [r for r in result["slots"] if r["slot"] == slot]
    require(len(matches)==1 and matches[0]["action"] == action, "PROTECTED_OR_UNKNOWN")
    require(not any(r["reason"] in {"MISSING","NAME_CONFLICT"} for r in result["slots"]), "INCOMPLETE_CHANNEL")
    live, archive = local(home/slot), local(home/"retired"/slot)
    origin, target = (live,archive) if action == "retire" else (archive,live)
    require(not os.path.lexists(target), "DESTINATION_EXISTS")
    size, tree = _tree(origin, content=True)
    plan = dict(action=action, slot=slot, origin=str(origin), target=str(target), bytes=size, tree=tree,
                channel_sha256=hashlib.sha256((home/"channel.json").read_bytes()).hexdigest())
    bind = hashlib.sha256(json.dumps(plan, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return dict(status="PREVIEW", plan=plan, expected_hash=bind, writes_performed=False, freed_bytes=0)


def manage(path, tool, action="list", slot=None, *, apply=False, expected_hash=None, idle_ok=False):
    path, _ = locate(path)
    home = project_home(path)
    if action == "list":
        require(not apply and not slot and not expected_hash, "READ_ONLY")
        return inventory(home)
    if not apply:
        return preview(home, action, slot)
    require(idle_ok and expected_hash and os.name=="nt", "REVIEW_AND_IDLE_REQUIRED")
    require(local(home/"update.lock").is_file(), "CHANNEL_NOT_ESTABLISHED")
    with lock(home):
        check = preview(home, action, slot)
        require(check["expected_hash"] == expected_hash, "PLAN_CHANGED")
        plan = check["plan"]
        origin, target = Path(plan["origin"]), Path(plan["target"])
        root = identity(local(tool))[0]
        _no_process_reference(origin)
        if action=="restore":
            _no_process_reference(target)
        idle(workspace(root,path))
        require(preview(home,action,slot)==check,"PLAN_CHANGED")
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
    p.add_argument("action", choices=["list","retire","restore"])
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
    except (Stop, OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(json.dumps(dict(status="BLOCKED", reason=str(exc) if isinstance(exc, Stop) else type(exc).__name__)))
        return 3


if __name__ == "__main__":
    sys.exit(main())
