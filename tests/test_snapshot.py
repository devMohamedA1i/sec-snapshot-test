import pytest

from sec_snapshot_test import SnapshotMismatch, SnapshotStore, serialize, unified_diff
from sec_snapshot_test.cli import main


def test_create_match_mismatch(tmp_path):
    store = SnapshotStore(tmp_path)
    assert store.assert_snapshot("a", {"b": 1})["status"] == "created"
    assert store.assert_snapshot("a", {"b": 1})["status"] == "matched"
    with pytest.raises(SnapshotMismatch) as exc:
        store.assert_snapshot("a", {"b": 2})
    assert '"b": 2' in str(exc.value)


def test_serialize_and_diff():
    assert serialize({"b": 1, "a": 2}).startswith('{\n  "a"')
    diff = unified_diff("one\n", "two\n")
    assert "-one" in diff and "+two" in diff


def test_cli_update_and_list(tmp_path, capsys, monkeypatch):
    import io

    monkeypatch.setattr("sys.stdin", io.StringIO("hello"))
    assert main(["check", "greeting", "--dir", str(tmp_path / "snaps"), "--update"]) == 0
    assert main(["list", "--dir", str(tmp_path / "snaps")]) == 0
    assert "greeting" in capsys.readouterr().out
