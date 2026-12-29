"""Compile canonical local plans; replace manuscript PDFs only in explicit install mode."""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"MSC-[A-Z0-9]+(?:-[A-Z0-9]+)*")


def local_plans(root: Path, *, allow_missing: bool = False) -> list[Path]:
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
    if manuscripts.is_symlink() or manuscripts.resolve() != manuscripts:
        raise ValueError("Unsafe local manuscript path")
    # Match canonical IDs explicitly: Windows globbing can match lowercase
    # submodule directories. Never inspect a registered external package.
    actual = set()
    for folder in manuscripts.iterdir():
        if not ID.fullmatch(folder.name) or folder.name in external:
            continue
        if folder.is_symlink() or folder.resolve() != folder or (folder / ".git").exists():
            raise ValueError("Unsafe local manuscript path")
        plan = folder / "main.tex"
        if plan.exists() or plan.is_symlink():
            actual.add(plan)
    if actual - expected or (not allow_missing and expected != actual):
        raise ValueError("Local manuscript inventory mismatch")
    if any(p.is_symlink() or p.parent.is_symlink() or p.resolve() != p
           or (p.exists() and not p.is_file()) for p in expected):
        raise ValueError("Unsafe local manuscript path")
    return sorted(expected)


def render_plan(src: Path, dest: Path) -> Path:
    if not src.is_file():
        raise ValueError("Missing canonical local plan: " + src.parent.name)
    if src.resolve() != src or src.parent.resolve() != src.parent:
        raise ValueError("Unsafe local manuscript path")
    # Inspect directory entries before os.walk descends, including junctions.
    for directory, dirs, files in os.walk(src.parent, followlinks=False):
        for name in dirs + files:
            path = Path(directory) / name
            if path.is_symlink() or path.resolve() != path or name == ".git":
                raise ValueError("Unsafe path in manuscript package: " + src.parent.name)
    shutil.copytree(src.parent, dest, ignore=shutil.ignore_patterns(
        "main.pdf", src.parent.name + ".pdf", "build", ".venv", "__pycache__", "original"))
    subprocess.run(
        ["latexmk", "-norc", "-pdf", "-latexoption=-no-shell-escape",
         "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
        cwd=dest, timeout=180, check=True,
    )
    pdf = dest / "main.pdf"
    if pdf.is_symlink() or not pdf.is_file() or pdf.stat().st_size < 300 or not pdf.read_bytes().startswith(b"%PDF-"):
        raise ValueError("No valid PDF: " + src.parent.name)
    return pdf


def validate_install_pdf(pdf: Path) -> None:
    result = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True,
                            text=True, errors="replace", timeout=30)
    match = re.search(r"(?m)^Pages:\s+(\d+)", result.stdout)
    if not match or int(match.group(1)) < 1:
        raise ValueError("No readable PDF pages")


def install_local_pdfs(plans: list[Path], build_dir: Path) -> None:
    # Each successful build is staged on the repository filesystem. The old
    # manuscript PDF is never removed first; replace is one atomic rename.
    build_dir.mkdir(parents=True, exist_ok=False)
    failures = []
    for src in plans:
        ident = src.parent.name
        target = src.parent / (ident + ".pdf")
        try:
            if target.is_symlink() or target.resolve() != target or (target.exists() and not target.is_file()):
                raise ValueError("Unsafe canonical PDF path")
            staged = build_dir / (ident + ".pdf")
            with tempfile.TemporaryDirectory(prefix=ident + "-", dir=build_dir) as tmp:
                pdf = render_plan(src, Path(tmp) / ident)
                validate_install_pdf(pdf)
                pdf.replace(staged)
            staged.replace(target)
            print("PASS PDF:", ident, "->", target)
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            failures.append(ident)
            print("FAIL PDF:", ident, exc)
    if failures:
        raise ValueError(f"{len(failures)} local PDF updates failed: " + ", ".join(failures))
    print(f"Installed {len(plans)} local PDFs; publication NOT_RUN")


def compile_all(root: Path = ROOT, pdf_dir: Path | None = None, *, install_pdfs: bool = False) -> None:
    root = root.resolve()
    if install_pdfs and pdf_dir is None:
        raise ValueError("Install requires --pdf-dir")
    if pdf_dir is not None:
        pdf_dir = pdf_dir.absolute()
        build = root / "build"
        if (build.is_symlink() or pdf_dir.resolve() != pdf_dir or pdf_dir.parent != build
                or pdf_dir.name == "site" or pdf_dir.exists() or pdf_dir.is_symlink()):
            raise ValueError("Export requires a new direct child of build/, except build/site")
    plans = local_plans(root, allow_missing=install_pdfs)
    if install_pdfs and pdf_dir is not None:
        if not shutil.which("pdfinfo"):
            raise ValueError("Missing pdfinfo: install Poppler and add it to PATH")
        install_local_pdfs(plans, pdf_dir)
        return
    with tempfile.TemporaryDirectory(prefix="arc-robo-compile-") as tmp:
        staging = Path(tmp) / "pdfs"
        staging.mkdir()
        for src in plans:
            pdf = render_plan(src, Path(tmp) / src.parent.name)
            if pdf_dir is not None:
                shutil.copyfile(pdf, staging / (src.parent.name + ".pdf"))
            print("PASS PDF:", src.parent.name)
        if pdf_dir is not None:
            shutil.copytree(staging, pdf_dir)
    print(f"Compiled {len(plans)} local plans; publication NOT_RUN")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", type=Path)
    parser.add_argument("--install-pdfs", action="store_true",
                        help="Build under --pdf-dir and replace successful canonical manuscript PDFs")
    args = parser.parse_args()
    try:
        compile_all(pdf_dir=args.pdf_dir, install_pdfs=args.install_pdfs)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print("FAIL:", exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
