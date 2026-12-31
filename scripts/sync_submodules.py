"""Sync submodule gitlink SHAs into config/public-projects.json and regenerate derived files.

Run after updating any submodule pointer in arc-robo, then commit and run
`python scripts/validate_repository.py`.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "config" / "public-projects.json"
OWNERS = ROOT / "config" / "manuscript-owners.json"


def _gitlink_sha(path: str) -> str:
    # Read from the Git index (falls back to HEAD) so newly staged submodule bumps work immediately.
    out = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "--stage", path], text=True
    ).strip()
    if out:
        parts = out.split()
        if parts[0] == "160000" and len(parts) >= 2:
            return parts[1]
    out = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-tree", "HEAD", path], text=True
    ).strip()
    return out.split()[2]


def main() -> int:
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    by_repo: dict[str, str] = {}
    changed = 0
    for proj in data.get("projects", []):
        sub = proj.get("submodule_path")
        if not sub:
            continue
        sha = _gitlink_sha(sub)
        by_repo[proj["repository"]] = sha
        if proj.get("snapshot_sha") != sha:
            proj["snapshot_sha"] = sha
            changed += 1
        src_state = proj.get("source_state")
        if isinstance(src_state, dict) and src_state.get("commit") != sha:
            src_state["commit"] = sha
            changed += 1
    if changed:
        REGISTRY.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Updated {changed} SHA field(s) in {REGISTRY.relative_to(ROOT)}")
    else:
        print("config/public-projects.json is already in sync with submodule gitlinks")
    if OWNERS.is_file():
        owners = json.loads(OWNERS.read_text(encoding="utf-8"))
        o_changed = 0
        for row in owners.get("papers", []):
            repo = row.get("owner_repository")
            if repo in by_repo and row.get("source_snapshot_sha") != by_repo[repo]:
                row["source_snapshot_sha"] = by_repo[repo]
                o_changed += 1
        if o_changed:
            OWNERS.write_text(json.dumps(owners, indent=2) + "\n", encoding="utf-8")
            print(f"Updated {o_changed} SHA field(s) in {OWNERS.relative_to(ROOT)}")
    for script in ("update_programme_state.py", "build_manuscripts_index.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / script)], check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
