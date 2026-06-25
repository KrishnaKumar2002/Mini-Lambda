from pathlib import Path


class SnapshotManager:
    def __init__(self, snapshot_root: Path = None):
        self.snapshot_root = snapshot_root or Path("./vm_manager/snapshots")
        self.snapshot_root.mkdir(parents=True, exist_ok=True)

    def create_snapshot(self, vm_id: str, memory_snapshot: Path, state_file: Path) -> Path:
        target = self.snapshot_root / f"{vm_id}.snap"
        memory_snapshot.rename(target)
        return target

    def restore_snapshot(self, snapshot_file: Path) -> Path:
        if not snapshot_file.exists():
            raise FileNotFoundError(f"Snapshot not found: {snapshot_file}")
        return snapshot_file
