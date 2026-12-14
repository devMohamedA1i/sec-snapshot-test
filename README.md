# sec-snapshot-test

JSON/text golden snapshot assertion library with unified diffs, create-on-first-run, and update mode.
Written in Python for application security and software supply-chain safety, it runs locally and its test suite is fully testable offline.

## Problem

Snapshot tests fail with unreadable dumps. This library stores deterministic JSON snapshots and reports unified diffs on mismatch.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Python API:

```python
from sec_snapshot_test import SnapshotStore

store = SnapshotStore("snapshots")
store.assert_snapshot("user", {"id": 1, "name": "Ada"})
```

3. Update snapshots from stdin:

```bash
printf 'hello' | sec-snapshot-test check greeting --dir snapshots --update
sec-snapshot-test list --dir snapshots
```

## Architecture

Values serialize deterministically (sorted JSON keys). First run writes the snapshot; later runs compare text and raise `SnapshotMismatch` with a unified diff. `--update` rewrites intentionally changed snapshots.

## Usage

CLI commands: `check NAME [--dir PATH] [--update] [--json-input]` and `list [--dir PATH]`.

## License

Apache-2.0. See [LICENSE](LICENSE).
