"""Snapshot assertion library."""

from .core import SnapshotMismatch, SnapshotStore, serialize, unified_diff

__version__ = "0.1.0"
__all__ = ["SnapshotMismatch", "SnapshotStore", "serialize", "unified_diff"]
