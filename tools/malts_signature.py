"""Detached offline verifier. Use a trusted copy and independently pinned trust metadata."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time

DOMAIN = b"MALTS\x00release/v1\x00Ed25519\x00"
PROJECT = "SssoGin/MALTS"


class Rejected(ValueError):
    pass


def need(test, reason):
    if not test:
        raise Rejected(reason)


def unique(items):
    result = {}
    for key, value in items:
        need(key not in result, "DUPLICATE_MEMBER")
        result[key] = value
    return result


def canonical(doc):
    return json.dumps(doc, ensure_ascii=True, sort_keys=True, allow_nan=False, separators=(",",":")).encode("ascii")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read(path, limit=65536):
    path = Path(os.path.abspath(path))
    need(not str(path).startswith(("\\\\","//")), "LOCAL_FILE_REQUIRED")
    for part in reversed((path, *path.parents)):
        need(not part.is_symlink() and not (part.exists() and getattr(part.lstat(),"st_file_attributes",0)&1024),
             "REGULAR_FILE_REQUIRED")
    need(path.is_file(), "REGULAR_FILE_REQUIRED")
    with path.open("rb") as f:
        raw = f.read(limit+1)
    need(0 < len(raw) <= limit, "SIZE_LIMIT")
    return raw


def fields(doc,*names):
    need(isinstance(doc,dict) and set(doc)==set(names), "INVALID_FIELDS")


def hex_bytes(text,length):
    need(isinstance(text,str) and re.fullmatch("[0-9a-f]{"+str(length*2)+"}",text), "INVALID_HEX")
    return bytes.fromhex(text)


def release_version(value):
    need(isinstance(value,str) and re.fullmatch(r"2(?:\.(?:0|[1-9][0-9]{0,4})){2}",value), "VERSION_REQUIRED")
    return tuple(map(int,value.split(".")))


def window(doc,now):
    need(type(doc["from"]) is int and type(doc["until"]) is int
         and 0 <= doc["from"] <= now < doc["until"],"EXPIRED_OR_NOT_YET_VALID")


def archive_record(archive,version):
    release_version(version)
    name="MALTS-"+version+".zip"
    need(Path(archive).name==name,"ARCHIVE_NAME")
    raw=read(archive,64*1024*1024)
    return dict(file=name,size=len(raw),sha256=digest(raw))


def verify(archive,version,envelope,trust,trust_sha256,*,allow_test=False,now=None,offline_bundle=None):
    """No installation, code execution from the archive, key discovery or networking."""
    now=int(time.time()) if now is None else now
    raw=read(trust)
    need(digest(raw)==trust_sha256,"TRUST_PIN_MISMATCH")
    policy=json.loads(raw,object_pairs_hook=unique)
    fields(policy,"schema","project","scope","from","until","floor","keys")
    scope="test" if allow_test else "production"
    need(policy["schema"]=="malts.trust/v1" and policy["scope"]==scope and policy["project"]==PROJECT, "TRUST_SCOPE")
    window(policy,now)
    need(release_version(version)>=release_version(policy["floor"]), "VERSION_BELOW_FLOOR")
    need(isinstance(policy["keys"],list) and 0<len(policy["keys"])<=32,"INVALID_TRUST")
    keys={}
    for item in policy["keys"]:
        fields(item,"id","public","from","until","revoked")
        key_id=digest(hex_bytes(item["public"],32))
        need(key_id==item["id"] and key_id not in keys and type(item["revoked"]) is bool,"INVALID_TRUST")
        keys[key_id]=item
    doc=json.loads(read(envelope),object_pairs_hook=unique)
    fields(doc,"statement","signature")
    data=doc["statement"]
    fields(data,"schema","project","scope","version","key","issued","archive","offline_sha256")
    need(data["schema"]=="malts.ed25519/v1" and data["project"]==PROJECT and data["scope"]==scope
         and data["version"]==version,"WRONG_RELEASE")
    need(isinstance(data["key"],str) and data["key"] in keys,"UNKNOWN_KEY")
    item=keys[data["key"]]
    need(not item["revoked"],"REVOKED_KEY")
    window(item,now)
    need(type(data["issued"]) is int and item["from"] <= data["issued"] <= now,"SIGNING_TIME")
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    try:
        Ed25519PublicKey.from_public_bytes(hex_bytes(item["public"],32)).verify(
            hex_bytes(doc["signature"],64),DOMAIN+canonical(data))
    except InvalidSignature as exc:
        raise Rejected("SIGNATURE_INVALID") from exc
    expected=archive_record(archive,version)
    need(canonical(data["archive"])==canonical(expected),"ARCHIVE_MISMATCH")
    if data["offline_sha256"] is not None:
        need(offline_bundle is not None, "OFFLINE_BUNDLE_REQUIRED")
        hex_bytes(data["offline_sha256"],32)
        from malts_offline import verify as verify_wheels, REQUIREMENTS
        verify_wheels(dict(folder=str(offline_bundle),sha256=data["offline_sha256"]),digest(read(REQUIREMENTS)))
    else:
        need(offline_bundle is None, "UNSIGNED_DEPENDENCIES")
    return dict(status="VERIFIED",scope=scope,version=version,key=item["id"],archive_sha256=expected["sha256"],
                offline_sha256=data["offline_sha256"],writes_performed=False)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive",required=True,type=Path)
    p.add_argument("--version",required=True)
    p.add_argument("--envelope",required=True,type=Path)
    p.add_argument("--trust",required=True,type=Path)
    p.add_argument("--trust-sha256",required=True,type=str.lower)
    p.add_argument("--offline-bundle",type=Path)
    p.add_argument("--allow-test",action="store_true",help="Accept only the separate test trust domain")
    try:
        result=verify(**vars(p.parse_args()))
    except (ImportError,ValueError,OSError,KeyError,TypeError,RecursionError) as exc:
        print(json.dumps(dict(status="BLOCKED",reason=str(exc) if isinstance(exc,Rejected) else type(exc).__name__)))
        return 3
    print(json.dumps(result))
    return 0


if __name__=="__main__":
    if sys.flags.isolated:
        sys.path.insert(0,str(Path(__file__).resolve().parent))
    sys.exit(main())
