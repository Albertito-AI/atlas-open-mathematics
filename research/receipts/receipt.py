"""Local, deterministic commitments to labelled research artefacts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys

VERSION = "atlas-receipt-v1"
MAX_TOTAL = 64 * 1024 * 1024
MAX_MANIFEST = 65536


def raw_digest(text):
    if not isinstance(text, str) or not re.fullmatch("[a-f0-9]{64}", text):
        raise ValueError("expected 64 lower-case hexadecimal digits")
    return bytes.fromhex(text)


def read_local(path, limit):
    """Use caller-supplied bindings only. Refuse special files and final symlinks."""
    path = Path(path)
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size > limit:
        raise ValueError("expected regular file within byte budget")
    with path.open("rb") as stream:
        if not os.path.samestat(info, os.fstat(stream.fileno())):
            raise ValueError("file replaced while opening")
        data = stream.read(limit + 1)
    if len(data) != info.st_size:
        raise ValueError("file size changed while reading")
    return data


def tree(leaves):
    if not leaves:
        raise ValueError("at least one leaf required")
    if len(leaves) == 1:
        return leaves[0]
    k = 1 << ((len(leaves) - 1).bit_length() - 1)
    return hashlib.sha256(b"\x01" + tree(leaves[:k]) + tree(leaves[k:])).digest()


def build(bindings, previous=None):
    if not 1 <= len(bindings) <= 128:
        raise ValueError("supply 1 to 128 labelled inputs")
    link = b"\0" if previous is None else b"\1" + raw_digest(previous)
    paths = {}
    for item in bindings:
        name, _, path = item.partition("=")
        if not path or not re.fullmatch("[a-z0-9][a-z0-9._-]{0,63}", name) or name in paths:
            raise ValueError("expected unique lower-case label and non-empty path")
        paths[name] = path
    files, leaves = [], []
    remaining = MAX_TOTAL
    for name, path in sorted(paths.items()):
        data = read_local(path, remaining)
        remaining -= len(data)
        digest = hashlib.sha256(data).digest()
        files.append({"bytes": len(data), "label": name, "sha256": digest.hex()})
        payload = bytes([len(name)]) + name.encode("ascii") + len(data).to_bytes(8, "big") + digest
        leaves.append(hashlib.sha256(b"\0" + payload).digest())
    digest = tree(leaves)
    header = b"\x02" + VERSION.encode("ascii") + len(files).to_bytes(2, "big")
    root = hashlib.sha256(header + link + digest).hexdigest()
    return {"files": files, "previous": previous, "root": root,
            "tree": digest.hex(), "version": VERSION}


def encode(receipt):
    text = json.dumps(receipt, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return text.encode("ascii") + b"\n"


def verify(manifest, root, bindings, previous=None):
    raw_digest(root)
    supplied = read_local(manifest, MAX_MANIFEST)
    receipt = build(bindings, previous)
    if receipt["root"] != root or encode(receipt) != supplied:
        raise ValueError("receipt, external root or supplied files disagree")
    return root


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(dest="mode", required=True)
    for name in ("build", "verify"):
        command = commands.add_parser(name, allow_abbrev=False)
        if name == "verify":
            command.add_argument("manifest")
            command.add_argument("--root", required=True)
        command.add_argument("--previous")
        command.add_argument("bindings", metavar="LABEL=PATH", nargs="+")
    args = parser.parse_args()
    try:
        if args.mode == "build":
            sys.stdout.buffer.write(encode(build(args.bindings, args.previous)))
        else:
            print(verify(args.manifest, args.root, args.bindings, args.previous))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
