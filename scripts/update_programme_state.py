"""Generate the root programme state from versioned registries (JSON is valid YAML 1.2)."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def render(root: Path) -> str:
    def read(path):
        return json.loads((root / path).read_text(encoding="utf-8"))
    projects = read("config/public-projects.json")["projects"]
    papers = read("config/manuscript-owners.json")["papers"]
    software = read("config/legacy-dependencies.json")["program_tools"]
    program = read("program.json")
    for record in projects + papers + software:
        source_state = record.get("source_state")
        if source_state is not None:
            pin = record.get("snapshot_sha", record.get("source_snapshot_sha"))
            if not pin or source_state.get("commit") != pin:
                raise ValueError("Source state is not pinned: " + record["id"])
    state = {
        "schema_version": 2,
        "repository_type": "research_program",
        "programme": program["programme"],
        "scientific_owner": program["owner"],
        "phase": "integrated_portfolio",
        "projects_registered": len(projects),
        "papers_registered": len(papers),
        "local_papers": sum(not p["submodule_path"] for p in papers),
        "external_papers": sum(bool(p["submodule_path"]) for p in papers),
        "applications": sum(p["kind"] == "application" for p in software),
        "libraries": sum(p["kind"] == "library" for p in software),
        "public_catalog_status": program["pages_status"],
        "pages_status": program["pages_status"],
        "hardware_validation_status": "not_run",
        "state_policy": "Declared portfolio and pinned source metadata only; missing evidence is unknown. Private source details are not copied. Check freshness separately.",
        "projects": [{**{k: p[k] for k in ("id", "repository", "visibility", "status", "snapshot_sha", "submodule_path")}, "source_state": p.get("source_state")} for p in projects],
        "papers": [{"id": p["id"], "owner_repository": p["owner_repository"], "status": p["status"], "status_basis": "ARC portfolio declaration", "source_snapshot_sha": p["source_snapshot_sha"], "source_path": p["source_path"], "submodule_path": p["submodule_path"], "source_state": p.get("source_state")} for p in papers],
        "software": [{k: p[k] for k in ("id", "kind", "repository", "relation", "snapshot_sha", "submodule_path", "declared_version", "source_state")} for p in software],
        "next_action": "audit_pinned_sources_and_update_evidence_gates",
    }
    return json.dumps(state, ensure_ascii=False, indent=2) + "\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = args.root / "PROJECT_STATE.yaml"
    try:
        expected = render(args.root)
        if args.check:
            if output.read_text(encoding="utf-8") != expected:
                print("FAIL: PROJECT_STATE.yaml differs from source registries")
                return 1
        else:
            output.write_text(expected, encoding="utf-8")
    except (OSError, ValueError, KeyError) as exc:
        print("FAIL:", exc)
        return 1
    print("PASS: programme state")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
