"""CLI for sec-snapshot-test."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import SnapshotMismatch, SnapshotStore


def build_parser():
    p = argparse.ArgumentParser(
        prog="sec-snapshot-test", description="Manage golden snapshot files."
    )
    sub = p.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="compare stdin JSON/text against a snapshot")
    check.add_argument("name")
    check.add_argument("--dir", type=Path, default=Path("snapshots"))
    check.add_argument("--update", action="store_true")
    check.add_argument(
        "--json-input", action="store_true", help="parse stdin as JSON before serializing"
    )
    lst = sub.add_parser("list", help="list snapshots")
    lst.add_argument("--dir", type=Path, default=Path("snapshots"))
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        store = SnapshotStore(args.dir)
        if args.command == "list":
            print(json.dumps(store.list_snapshots()))
            return 0
        raw = sys.stdin.read()
        value = json.loads(raw) if args.json_input else raw
        result = store.assert_snapshot(args.name, value, update=args.update)
        print(json.dumps(result))
        return 0
    except SnapshotMismatch as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
