"""Sync submodule gitlink SHAs into config/public-projects.json and regenerate derived files.

Run after updating any submodule pointer in arc-robo, then commit and run
`python scripts/validate_repository.py`.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "config" / "public-projects.json"
OWNERS = ROOT / "config" / "manuscript-owners.json"
CIVILIAN = {name: f"manuscripts/{name}" for name in ("msc-hri-safety", "msc-rvi")}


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


def _verified_pin(name: str, path: str) -> str:
    if CIVILIAN[name] != path:
        raise ValueError(f"Unexpected submodule path: {name}")
    entry = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "--stage", "--", path], text=True
    ).splitlines()
    if len(entry) != 1 or entry[0].split()[:1] != ["160000"] or entry[0].split()[2] != "0":
        raise ValueError(f"Expected a single staged gitlink: {name}")
    sha = entry[0].split()[1]
    local = ROOT / path
    top = subprocess.check_output(["git", "-C", str(local), "rev-parse", "--show-toplevel"], text=True).strip()
    if local.is_symlink() or Path(top).resolve() != local.resolve():
        raise ValueError(f"Submodule is not initialized: {name}")
    kind = subprocess.check_output(["git", "-C", str(local), "cat-file", "-t", sha], text=True).strip()
    if kind != "commit":
        raise ValueError(f"Gitlink is not a commit: {name}")
    return sha


def _source_blob(submodule: str, commit: str, path: str) -> str | None:
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        return None
    if not isinstance(path, str) or not path or path.startswith("/") or ".." in path.split("/"):
        return None
    result = subprocess.run(
        ["git", "-C", str(ROOT / submodule), "rev-parse", "--verify", f"{commit}:{path}"],
        capture_output=True, text=True, check=False,
    )
    if result.returncode:
        return None
    oid = result.stdout.strip()
    kind = subprocess.run(["git", "-C", str(ROOT / submodule), "cat-file", "-t", oid],
                          capture_output=True, text=True, check=False)
    return oid if kind.returncode == 0 and kind.stdout.strip() == "blob" else None


def _refresh_state(record: dict, sha: str, submodule: str, *, private: bool) -> int:
    state = record.get("source_state")
    if state is None:
        return 0
    if private:
        raise ValueError("Private source state must not be copied into ARC")
    if state.get("commit") == sha:
        return 0
    old = state.get("commit")
    path = state.get("source_path", state.get("path"))
    before = _source_blob(submodule, old, path) if old else None
    after = _source_blob(submodule, sha, path)
    if before and before == after:
        state["commit"] = sha
    else:
        # Do not claim a new source revision confirms an old scientific summary.
        record["source_state"] = None
        print(f"Source summary needs review: {record['id']}")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", choices=sorted(CIVILIAN), action="append",
                        help="Refresh only the specified civilian manuscript repository")
    args = parser.parse_args()
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    owners = json.loads(OWNERS.read_text(encoding="utf-8")) if OWNERS.is_file() else None
    if args.project and owners is None:
        raise ValueError("Manuscript owner registry missing")
    selected = set(args.project or [])
    safe = {}
    by_repo: dict[str, str] = {}
    changed = 0
    for proj in data.get("projects", []):
        sub = proj.get("submodule_path")
        if not sub:
            continue
        name = proj["id"]
        if selected and name not in selected:
            if _gitlink_sha(sub) != proj.get("snapshot_sha"):
                raise ValueError("An unselected gitlink differs from its registry; stage only the intended update")
            continue
        if name in CIVILIAN:
            if proj["repository"] != f"MatPomGit/{name}":
                raise ValueError(f"Unexpected repository: {name}")
            private = name == "msc-hri-safety"
            if proj.get("visibility") != ("private" if private else "public"):
                raise ValueError(f"Unexpected visibility: {name}")
            sha = _gitlink_sha(sub)
            if selected or sha != proj.get("snapshot_sha"):
                sha = _verified_pin(name, sub)
            safe[proj["repository"]] = (sub, private)
        else:
            sha = _gitlink_sha(sub)
        by_repo[proj["repository"]] = sha
        if proj.get("snapshot_sha") != sha:
            proj["snapshot_sha"] = sha
            changed += 1
        if name in CIVILIAN:
            changed += _refresh_state(proj, sha, sub, private=safe[proj["repository"]][1])
        else:
            src_state = proj.get("source_state")
            if isinstance(src_state, dict) and src_state.get("commit") != sha:
                src_state["commit"] = sha
                changed += 1
    if selected and selected != {repo.rsplit("/", 1)[-1] for repo in safe}:
        raise ValueError("Selected project missing from registry")
    o_changed = 0
    if owners is not None:
        for row in owners.get("papers", []):
            repo = row.get("owner_repository")
            if repo not in by_repo:
                continue
            if row.get("source_snapshot_sha") != by_repo[repo]:
                row["source_snapshot_sha"] = by_repo[repo]
                o_changed += 1
            if repo in safe:
                sub, private = safe[repo]
                if row.get("submodule_path") != sub:
                    raise ValueError(f"Unexpected owner submodule: {row['id']}")
                o_changed += _refresh_state(row, by_repo[repo], sub, private=private)
    if changed:
        REGISTRY.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Updated {changed} field(s) in {REGISTRY.relative_to(ROOT)}")
    else:
        print("config/public-projects.json is already in sync with submodule gitlinks")
    if o_changed:
        OWNERS.write_text(json.dumps(owners, indent=2) + "\n", encoding="utf-8")
        print(f"Updated {o_changed} field(s) in {OWNERS.relative_to(ROOT)}")
    for script in ("update_programme_state.py", "build_manuscripts_index.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / script)], check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
