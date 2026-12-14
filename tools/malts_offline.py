"""Build and verify a local wheel manifest. Never download or install during verification."""
from __future__ import annotations

import argparse
from email.parser import BytesParser
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import sysconfig
import zipfile

if __name__ == "__main__" and sys.flags.isolated:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from mcp_config_check import ConfigError, _path, _read
from v2_evidence import EvidenceCorrupt

INDEX = "MALTS-OFFLINE.json"
REQUIREMENTS = Path(__file__).resolve().with_name("v2_mcp_requirements.txt")


def need(condition, message):
    if not condition:
        raise ConfigError("OFFLINE_" + message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def inspect_wheel(path):
    need(path.is_file() and path.stat().st_nlink == 1 and path.stat().st_size <= 128*1024*1024,
         "WHEEL_UNSAFE")
    match = re.fullmatch(r"([a-zA-Z0-9_.]+)-([0-9A-Za-z.+_!]+)-(?:[0-9]\w*-)?[\w.]+-[\w.]+-[\w.]+\.whl", path.name)
    need(match and path.name.isascii(), "WHEEL_NAME")
    name, version = match.groups()
    try:
        with zipfile.ZipFile(path) as z:
            names = [item for item in z.infolist() if re.fullmatch(r"[^/]+\.dist-info/METADATA", item.filename)]
            need(len(names)==1 and names[0].file_size <= 2**20, "WHEEL_METADATA")
            meta = BytesParser().parsebytes(z.read(names[0]), headersonly=True)
            need(normalize(meta.get("Name", "")) == normalize(name) and meta.get("Version") == version,
                 "WHEEL_METADATA")
            need(all("@" not in req and "://" not in req for req in meta.get_all("Requires-Dist", [])),
                 "DIRECT_REFERENCE")
    except (zipfile.BadZipFile, RuntimeError, NotImplementedError) as error:
        raise ConfigError("OFFLINE_WHEEL_CORRUPT") from error
    with path.open("rb") as stream:
        checksum = hashlib.file_digest(stream, "sha256").hexdigest()
    return dict(file=path.name, name=normalize(name), version=version, bytes=path.stat().st_size, sha256=checksum)


def manifest(directory, requirements):
    folder = _bundle_path(directory)
    need(folder.is_dir() and ".." not in folder.parts, "LOCAL_FOLDER_REQUIRED")
    files = sorted(item for item in folder.iterdir() if item.name != INDEX)
    need(1 <= len(files) <= 128, "FILE_COUNT")
    wheels = [inspect_wheel(_bundle_path(p)) for p in files]
    versions = {r["name"]: r["version"] for r in wheels}
    need(len(versions)==len(wheels), "DUPLICATE_WHEEL")
    for line in requirements.decode("utf8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            match = re.fullmatch(r"([\w.-]+)==([\w.+!]+)", line)
            need(match and versions.get(normalize(match[1])) == match[2], "REQUIRED_WHEEL_MISSING")
    return dict(schema="malts.offline/v1", interpreter=sys.implementation.cache_tag,
                platform=sysconfig.get_platform(), requirements_sha256=sha(requirements), wheels=wheels)


def canonical(index):
    return (json.dumps(index, sort_keys=True, indent=2, ensure_ascii=True)+"\n").encode()


def check_closure(folder, index):
    # A dry run with a report is a non-installing resolution, including on
    # externally managed interpreters. Do not disable their protection.
    code = """import ensurepip,pathlib,runpy,sys
wheels=list((pathlib.Path(ensurepip.__file__).parent/'_bundled').glob('pip-*.whl'))
if len(wheels)!=1:raise RuntimeError('Bundled pip unavailable')
sys.path.insert(0,str(wheels[0]))
sys.argv=['pip','install','--dry-run','--ignore-installed','--no-index','--disable-pip-version-check',
          '--quiet','--report','-',
          '--only-binary=:all:','--no-input','--no-cache-dir','--find-links',sys.argv[1],'-r',sys.argv[2]]
runpy.run_module('pip',run_name='__main__',alter_sys=True)
"""
    env = {k:v for k,v in os.environ.items() if not k.upper().startswith("PIP_")}
    env.update(PIP_CONFIG_FILE=os.devnull, PIP_NO_INDEX="1")
    proc = subprocess.run([sys.executable,"-I","-B","-X","utf8","-c",code,str(folder),str(REQUIREMENTS)],
                          capture_output=True,timeout=120,env=env)
    need(proc.returncode == 0, "DEPENDENCY_CLOSURE_OR_PLATFORM")
    try:
        records = json.loads(proc.stdout)["install"]
        resolved = {(normalize(row["metadata"]["name"]),row["metadata"]["version"]) for row in records}
    except (TypeError, ValueError, KeyError, AttributeError) as exc:
        raise ConfigError("OFFLINE_RESOLUTION_REPORT") from exc
    # Every locked wheel is installed, including transitives. Refuse extra
    # distributions even if the resolver itself can ignore them.
    need(len(records) == len(resolved) and
         resolved == {(row["name"],row["version"]) for row in index["wheels"]}, "UNEXPECTED_DISTRIBUTION")


def _bundle_path(value):
    try:
        return _path(value)
    except EvidenceCorrupt as exc:
        raise ConfigError("OFFLINE_UNSAFE_LINK") from exc


def prepare(folder, apply=False):
    directory = _bundle_path(folder)
    index = manifest(directory, _read(REQUIREMENTS))
    check_closure(directory, index)
    data = canonical(index)
    path = _bundle_path(directory/INDEX)
    if path.exists():
        need(_read(path)==data, "EXISTING_MANIFEST_DIFFERS")
        return index, sha(data), "CURRENT"
    if apply:
        with path.open("xb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
    return index, sha(data), "CREATED" if apply else "PREVIEW"


def verify(binding, requirements_hash, *, resolve=True):
    need(isinstance(binding,dict) and set(binding)=={"folder","sha256"} and isinstance(binding["folder"],str)
         and isinstance(binding["sha256"],str) and re.fullmatch("[0-9a-f]{64}",binding["sha256"]), "BINDING")
    directory = _bundle_path(binding["folder"])
    path = _bundle_path(directory/INDEX)
    need(path.is_file(), "MANIFEST_MISSING")
    raw = _read(path)
    need(sha(raw)==binding["sha256"], "MANIFEST_HASH")
    requirement = _read(REQUIREMENTS)
    need(sha(requirement)==requirements_hash.lower(), "PAYLOAD_MISMATCH")
    index = manifest(directory, requirement)
    need(raw == canonical(index), "CONTENT_OR_PLATFORM_CHANGED")
    if resolve:
        check_closure(directory, index)
    return index


def locked(index, *, bootstrap=False):
    return "".join("{name}=={version} --hash=sha256:{sha256}\n".format(**item) for item in index["wheels"]
                   if not bootstrap or item["name"]=="pip").encode("ascii")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=["prepare","verify"])
    parser.add_argument("--wheelhouse",type=Path,required=True)
    parser.add_argument("--expected-sha256")
    parser.add_argument("--apply",action="store_true")
    args=parser.parse_args()
    try:
        if args.action=="prepare":
            need(not args.expected_sha256, "UNEXPECTED_HASH")
            data, checksum, status=prepare(args.wheelhouse,args.apply)
        else:
            need(not args.apply and args.expected_sha256, "READ_ONLY_VERIFICATION_REQUIRES_HASH")
            checksum=args.expected_sha256.lower()
            data=verify(dict(folder=str(args.wheelhouse),sha256=checksum),sha(_read(REQUIREMENTS)))
            status="VERIFIED"
        print(json.dumps(dict(status=status,sha256=checksum,wheels=len(data["wheels"]),platform=data["platform"],
                              interpreter=data["interpreter"],writes_performed=status=="CREATED")))
        return 0
    except (OSError, ValueError, TypeError, subprocess.SubprocessError) as error:
        print(json.dumps(dict(status="BLOCKED", reason=str(error) if isinstance(error,ConfigError) else type(error).__name__)))
        return 3


if __name__=="__main__":
    sys.exit(main())
