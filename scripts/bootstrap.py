"""Convenience entrypoint: pinned submodule checkout or read-only live audit."""
from __future__ import annotations
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def main(argv:list[str]|None=None) -> int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument("--mode",choices=("reproduce","audit-live"),required=True)
    p.add_argument("--require-current",action="store_true")
    p.add_argument("--include-private",action="store_true",help="Fetch private submodules using separately configured credentials")
    a=p.parse_args(argv)
    root=a.root.resolve()
    if a.mode=="audit-live":
        try:
            from check_freshness import run
        except ImportError:
            from scripts.check_freshness import run
        return run(root,a.require_current)
    if not (root/".gitmodules").is_file():
        print("NO_SUBMODULES: programme registry uses links only; nothing to fetch")
        return 0
    if not (root/".git").exists():
        print("BLOCKED: requires an actual Git checkout for submodules")
        return 2
    try:
        from validate_repository import validate
    except ImportError:
        from scripts.validate_repository import validate
    if validate(root, "scaffold"):
        print("BLOCKED: programme registry or gitlink validation failed")
        return 2
    projects=json.loads((root/"config/public-projects.json").read_text(encoding="utf-8"))["projects"]
    projects += json.loads((root/"config/legacy-dependencies.json").read_text(encoding="utf-8")).get("program_tools", [])
    selected=[p["submodule_path"] for p in projects if p.get("submodule_path")
              and (p["visibility"]=="public" or a.include_private)]
    skipped=sum(bool(p.get("submodule_path")) and p["visibility"]=="private"
                and not a.include_private for p in projects)
    if skipped:
        print(f"PRIVATE_SKIPPED: {skipped}; use --include-private with authorized credentials")
    if not selected:
        print("NO_SELECTED_SUBMODULES: no checkout requested")
        return 0
    env=os.environ.copy()
    env["GIT_TERMINAL_PROMPT"]="0"
    try:
        r=subprocess.run(["git","-C",str(root),"submodule","update","--init","--checkout","--",*selected],
            env=env,check=False,timeout=120)
    except (FileNotFoundError,OSError,subprocess.TimeoutExpired):
        print("UNAVAILABLE: git or credentials inaccessible")
        return 3
    if r.returncode != 0:
        print("UNAVAILABLE: submodule checkout failed; check approved GitHub App access")
        return 3
    print("PINNED_OK: submodules fetched at commits recorded by parent Git")
    return 0

if __name__=="__main__": sys.exit(main())
