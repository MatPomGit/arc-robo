"""Compile canonical local manuscript plans without writing to their source directories."""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"MSC-[A-Z0-9]+(?:-[A-Z0-9]+)*")


def local_plans(root: Path) -> list[Path]:
    program = json.loads((root / "program.json").read_text(encoding="utf-8"))
    owners = json.loads((root / "config/manuscript-owners.json").read_text(encoding="utf-8"))["papers"]
    expected = set()
    external = set()
    seen = set()
    for row in owners:
        ident = row["id"]
        if not ID.fullmatch(ident) or ident in seen:
            raise ValueError("Invalid or duplicate manuscript ID")
        seen.add(ident)
        if row.get("owner_repository") != program["repository_full_name"]:
            external.add(ident)
            continue
        rel = Path("manuscripts") / ident / "main.tex"
        if row.get("local_plan_path") != rel.as_posix():
            raise ValueError("Missing canonical local plan: " + ident)
        expected.add(root / rel)
    manuscripts = root / "manuscripts"
    if manuscripts.is_symlink():
        raise ValueError("Unsafe local manuscript path")
    # Match canonical IDs explicitly: Windows globbing can match lowercase
    # submodule directories. Never inspect a registered external package.
    actual = set()
    for folder in manuscripts.iterdir():
        if not ID.fullmatch(folder.name) or folder.name in external:
            continue
        if folder.is_symlink():
            raise ValueError("Unsafe local manuscript path")
        plan = folder / "main.tex"
        if plan.exists() or plan.is_symlink():
            actual.add(plan)
    if expected != actual:
        raise ValueError("Local manuscript inventory mismatch")
    if any(p.is_symlink() or p.parent.is_symlink() or not p.is_file() for p in expected):
        raise ValueError("Unsafe local manuscript path")
    return sorted(expected)


def compile_all(root: Path = ROOT, pdf_dir: Path | None = None) -> None:
    root = root.resolve()
    if pdf_dir is not None:
        pdf_dir = pdf_dir.absolute()
        build = root / "build"
        if (build.is_symlink() or pdf_dir.resolve() != pdf_dir or pdf_dir.parent != build
                or pdf_dir.name == "site" or pdf_dir.exists() or pdf_dir.is_symlink()):
            raise ValueError("Export requires a new direct child of build/, except build/site")
    plans = local_plans(root)
    with tempfile.TemporaryDirectory(prefix="arc-robo-compile-") as tmp:
        staging = Path(tmp) / "pdfs"
        staging.mkdir()
        for src in plans:
            dest = Path(tmp) / src.parent.name
            for path in src.parent.rglob("*"):
                if path.is_symlink():
                    raise ValueError("Symlink in manuscript package: " + src.parent.name)
            shutil.copytree(src.parent, dest, ignore=shutil.ignore_patterns("main.pdf", "build", ".venv", "__pycache__", "original"))
            subprocess.run(
                ["latexmk", "-norc", "-pdf", "-latexoption=-no-shell-escape",
                 "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                cwd=dest, timeout=180, check=True,
            )
            pdf = dest / "main.pdf"
            if not pdf.is_file() or pdf.stat().st_size < 300 or not pdf.read_bytes().startswith(b"%PDF-"):
                raise ValueError("No valid PDF: " + src.parent.name)
            if pdf_dir is not None:
                shutil.copyfile(pdf, staging / (src.parent.name + ".pdf"))
            print("PASS PDF:", src.parent.name)
        if pdf_dir is not None:
            shutil.copytree(staging, pdf_dir)
    print(f"Compiled {len(plans)} local plans; publication NOT_RUN")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", type=Path)
    args = parser.parse_args()
    try:
        compile_all(pdf_dir=args.pdf_dir)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print("FAIL:", exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
