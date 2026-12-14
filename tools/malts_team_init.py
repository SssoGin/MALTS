"""Set up the shared, data-only MALTS project entry in a trusted checkout."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

if __name__ == "__main__" and sys.flags.isolated:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from malts_team import Stop, local, read_profile, relative_file, require


def identifier(name):
    name = name.strip()
    require(re.fullmatch(r"[\w .-]{1,100}", name), "INVALID_TEAM_NAME")
    stem = re.sub(r"^MALTS_", "", name, flags=re.I)
    require(stem.strip(" .-_"), "INVALID_TEAM_NAME")
    suffix = re.sub(r"[^A-Za-z0-9_-]+", "_", stem).strip("_-")
    if not stem.isascii() or len(suffix) > 58:
        suffix = (suffix[:45] + "_" if suffix else "") + hashlib.sha256(stem.encode()).hexdigest()[:12]
    require(suffix, "INVALID_TEAM_NAME")
    return "MALTS_" + suffix


def setup(root, members, name=None, context_manifest=None, apply=False):
    root = local(root)
    require(root.is_dir() and root.parent != root, "CHECKOUT_ROOT_REQUIRED")
    require(not (root / ".malts").exists() and not (root / "runtime/v2_binding.json").exists(),
            "SHARED_ROOT_REQUIRED")
    require(not any(os.path.lexists(p / "MALTS/project.json") for p in root.parents),
            "NESTED_TEAM_REVIEW")
    config = local(root / "MALTS")
    require(not config.exists() or (config.is_dir() and not (config / "VERSION").exists()),
            "CONFIG_DIRECTORY_CONFLICT")
    home = relative_file(root, members)
    require(home.is_dir() and not home.is_relative_to(config), "EXISTING_MEMBERS_DIRECTORY_REQUIRED")
    name = root.name if name is None else name.strip()
    profile = dict(schema="malts.project/v1", id=identifier(name), members=members)
    if context_manifest is not None:
        manifest = relative_file(root, context_manifest)
        require(manifest.is_file(), "CONTEXT_MANIFEST_MISSING")
        target = relative_file(root, read_profile(manifest).get("project_file"))
        require(target.is_file(), "PROJECT_FILE_MISSING")
        profile["context_manifest"] = context_manifest

    guide = (f"# {name} · {profile['id']}\n\n"
             "在自己的已有 v2 成员目录或子目录中正常布置任务。成功检查七天后才再次查询。"
             "需要可运行本地工具的客户端、Python 3.11 以上和 PowerShell 7。"
             "正式安装 2.5 起，默认由本机共享更新所选客户端。可暂停、固定项目或关闭本机检查。不共用数据库。\n\n"
             "Start a task in your existing v2 member workspace. No enrollment prompt. "
             "A compatible v2 installation and a trusted host with local tool access are required. "
             "As of 2.5 the verified installed entry updates the shared installation. Older v2 uses isolated compatibility.\n")
    notice = ("<!-- MALTS:team-entry:v1 -->\n"
              "## MALTS team workspace / 团队工作区\n\n"
              "Use MALTS/project.json in this trusted checkout. For a new authorized task inside "
              "an existing v2 member directory, run once (skip read-only work and duplicate checks): "
              "python -I -B <entry> project --workspace <member-path> --tool-root <original-host-root>. "
              "Use the original installed tools/malts_team.py on 2.5+ for shared updates. Older v2 can use MALTS/malts_team.py in isolation. "
              "Add --idle only when related writers are idle. Honor host permissions. Never guess a member "
              "from the shared root or reinitialize. Respect BLOCKED. Use the returned workspace and "
              "rediscover the original host after update or a returned legacy tool_root. Honor held runtime_root and the task binding. "
              "Do not mix a stale MCP. 每周自动检查，无需手发启用指令。\n"
              "<!-- /MALTS:team-entry:v1 -->\n").encode()
    script = Path(__file__).with_name("malts_team.py").read_bytes()
    files = {"MALTS/README.md": guide.encode(), "MALTS/malts_team.py": script,
             "MALTS/project.json": (json.dumps(profile, ensure_ascii=False, indent=2) + "\n").encode(),
             "AGENTS.md": notice, "CLAUDE.md": notice}
    changes = {}
    for key, data in files.items():
        p = local(root / key)
        if not p.exists():
            changes[p] = (None, data)
            continue
        require(p.is_file() and p.stat().st_nlink == 1, "REVIEW_FILE:" + key)
        before = p.read_bytes()
        normalized = before.replace(b"\r\n", b"\n")
        if normalized == data or (key == "MALTS/project.json" and read_profile(p) == profile):
            continue
        if data == notice:
            before.decode("utf-8-sig")
            if normalized.count(b"<!-- MALTS:team-entry:v1 -->") == 1 and notice in normalized:
                continue
            require(b"MALTS:team-entry" not in before and b"malts_team.py" not in before,
                    "REVIEW_EXISTING_ENTRY:" + key)
            addition = b"\n\n" + notice
            changes[p] = (before, addition.replace(b"\n", b"\r\n") if b"\r\n" in before else addition)
        else:
            raise Stop("REVIEW_EXISTING_FILE:" + key)

    if apply and changes:
        local(config).mkdir(exist_ok=True)
        for p, (old, chunk) in changes.items():
            local(p)
            if old is None:
                with p.open("xb") as stream:
                    stream.write(chunk)
            else:
                with p.open("r+b") as stream:
                    require(os.fstat(stream.fileno()).st_nlink == 1 and stream.read() == old, "ENTRY_CHANGED")
                    stream.seek(0, os.SEEK_END)
                    stream.write(chunk)
            require(p.read_bytes() == (old or b"") + chunk, "VERIFY_ENTRY")
    return dict(profile=profile, changes={p.relative_to(root).as_posix():
                "create" if old is None else "append" for p, (old, _) in changes.items()},
                status=("APPLIED" if apply else "PREVIEW") if changes else "CURRENT")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--name")
    parser.add_argument("--members", required=True)
    parser.add_argument("--context-manifest")
    parser.add_argument("--apply", action="store_true")
    try:
        print(json.dumps(setup(**vars(parser.parse_args())), ensure_ascii=True))
    except (Stop, ValueError, OSError) as exc:
        print(json.dumps(dict(status="BLOCKED", reason=str(exc) if isinstance(exc, Stop) else type(exc).__name__)))
        sys.exit(2)
