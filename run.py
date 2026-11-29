"""One-command offline integration panel; fetch only its public pinned dependencies."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import venv

from scripts.run_integration import COMPONENTS
from scripts.validate_repository import validate

ROOT = Path(__file__).resolve().parent


def missing_software(root):
    records = json.loads((root / "config/legacy-dependencies.json").read_text(encoding="utf-8"))["program_tools"]
    by_id = {record["id"]: record for record in records}
    paths = []
    for name in COMPONENTS:
        path = "software/" + name
        record = by_id[name]
        if record["visibility"] != "public" or record["submodule_path"] != path:
            raise ValueError(f"Unapproved software dependency: {name}")
        if not (root / path / ".git").exists():
            paths.append(path)
    return paths


def bootstrap(root):
    if sys.version_info < (3, 11):
        raise RuntimeError("Python 3.11+ required")
    findings = validate(root, "scaffold")
    if findings:
        raise ValueError("Invalid repository contract: " + "; ".join(findings))
    paths = missing_software(root)
    if paths:
        env = os.environ.copy()
        env["GIT_TERMINAL_PROMPT"] = "0"
        subprocess.run(["git", "-C", str(root), "submodule", "update", "--init", "--checkout", "--", *paths],
                       env=env, check=True, timeout=120)
    environment = root / ".venv"
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.is_file():
        venv.EnvBuilder(with_pip=True).create(environment)
    return python


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", action="store_true", help="Run the same offline test without Tk")
    args = parser.parse_args()
    try:
        python = bootstrap(ROOT)
        entry = "scripts/run_integration.py" if args.cli else "scripts/integration_panel.py"
        cmd = [str(python), str(ROOT / entry)]
        if args.cli:
            cmd.extend(["--mode", "offline"])
        return subprocess.call(cmd, cwd=ROOT)
    except (OSError, ValueError, RuntimeError, KeyError, subprocess.SubprocessError) as exc:
        print(f"Start failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
