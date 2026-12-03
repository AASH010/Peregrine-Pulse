"""Tests for the tracking contract, metrics, README sync and SVG generation."""

from __future__ import annotations

import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from tracking.cli import main  # noqa: E402
from tracking.metrics import commit_activity, compute_metrics  # noqa: E402
from tracking.plan_parser import parse_plan, validate_plan  # noqa: E402
from tracking.readme_sync import replace_block  # noqa: E402
from tracking.svg_render import badges_svg, milestones_svg, progress_svg, taskmap_svg  # noqa: E402

MILESTONES = "\n".join(f"| M{i} | Milestone {i} | Objective {i} | — |" for i in range(1, 5))
GATES = "\n".join(f"- [ ] M{i}-G1 Gate {i}" for i in range(1, 5))


def make_plan(task_rows: str, gates: str = GATES) -> str:
    return f"""
| Concept | Name | Prefix |
|---|---|---|
| C01 | Contracts | CON |
| C02 | Decision | DEC |

| ID | Name | Objective | Depends on |
|---|---|---|---|
{MILESTONES}

{gates}

| ID | Task | Owner | Pri | MS | Depends | Done when | Status |
|---|---|---|---|---|---|---|---|
{task_rows}
"""


def row(task_id: str, pri="P0", ms="M1", deps="—", status="todo", owner="BE") -> str:
    return f"| {task_id} | Task {task_id} | {owner} | {pri} | {ms} | {deps} | done when | {status} |"


def errors_for(rows: str) -> list[str]:
    return validate_plan(parse_plan(make_plan(rows)))


def test_real_plan_satisfies_the_contract():
    plan = parse_plan((ROOT / "PROJECT_PLAN.md").read_text(encoding="utf-8"))
    assert validate_plan(plan) == []
    assert len(plan.tasks) > 60
    assert len(plan.milestones) == 4
    assert {task.owner for task in plan.tasks} == {"AI", "BE", "FE", "MENTOR"}


def test_requirement_ids_are_not_treated_as_tasks():
    plan = parse_plan(make_plan("| NFR-01 | Honesty | text |\n| FR-01 | Receive | a | b |"))
    assert plan.tasks == []
    assert plan.errors == []


def test_valid_minimal_plan():
    assert errors_for(row("CON-01") + "\n" + row("DEC-01", deps="CON-01")) == []


@pytest.mark.parametrize(
    "rows,fragment",
    [
        (row("CON-01") + "\n" + row("CON-01"), "duplicate task id"),
        (row("CON-01", deps="CON-09"), "unknown task"),
        (row("CON-01", status="finished"), "invalid status"),
        (row("CON-01", pri="P9"), "invalid priority"),
        (row("CON-01", ms="M9"), "invalid milestone"),
        (row("CON-01", owner="NOBODY"), "invalid owner"),
        (row("CON-01", ms="M2") + "\n" + row("DEC-01", ms="M1", deps="CON-01"), "later milestone"),
        (row("CON-01", pri="P2") + "\n" + row("DEC-01", deps="CON-01"), "optional task"),
        (row("CON-01", deps="DEC-01") + "\n" + row("DEC-01", deps="CON-01"), "cycle"),
        ("| CON-01 | only | three |", "columns"),
        ("| CON-01 | Task | P0 | M1 | — | the old seven-column format | todo |", "columns"),
    ],
)
def test_violations_are_reported(rows, fragment):
    assert any(fragment in e for e in errors_for(rows)), errors_for(rows)


def test_progress_is_derived_from_statuses_only():
    rows = "\n".join(
        [
            row("CON-01", status="done"),
            row("CON-02", status="doing"),
            row("DEC-01"),
            row("DEC-02", pri="P2", status="done"),
        ]
    )
    metrics = compute_metrics(parse_plan(make_plan(rows)))
    assert (metrics["core_done"], metrics["core_total"], metrics["core_pct"]) == (1, 3, 33.3)
    assert (metrics["optional_done"], metrics["optional_total"]) == (1, 1)
    m1 = next(m for m in metrics["milestones"] if m["id"] == "M1")
    assert m1["status"] == "in progress"


def test_progress_is_also_reported_per_owner():
    rows = "\n".join(
        [
            row("CON-01", owner="BE", status="done"),
            row("CON-02", owner="BE"),
            row("DEC-01", owner="AI"),
            row("DEC-02", owner="AI", pri="P2"),
        ]
    )
    owners = {o["owner"]: o for o in compute_metrics(parse_plan(make_plan(rows)))["owners"]}
    assert (owners["BE"]["core_done"], owners["BE"]["core_total"]) == (1, 2)
    assert (owners["AI"]["core_done"], owners["AI"]["core_total"], owners["AI"]["total"]) == (0, 1, 2)
    assert owners["FE"]["total"] == 0 and owners["MENTOR"]["total"] == 0


def test_milestone_needs_both_tasks_and_gates():
    rows = row("CON-01", status="done")
    unticked = compute_metrics(parse_plan(make_plan(rows)))
    assert next(m for m in unticked["milestones"] if m["id"] == "M1")["status"] != "complete"
    ticked_gates = GATES.replace("- [ ] M1-G1", "- [x] M1-G1")
    ticked = compute_metrics(parse_plan(make_plan(rows, ticked_gates)))
    assert next(m for m in ticked["milestones"] if m["id"] == "M1")["status"] == "complete"
    assert ticked["milestones_done"] == 1 and ticked["milestones_total"] == 4


def test_blocked_task_blocks_the_milestone():
    metrics = compute_metrics(parse_plan(make_plan(row("CON-01", status="blocked"))))
    assert next(m for m in metrics["milestones"] if m["id"] == "M1")["status"] == "blocked"


def test_milestone_with_only_optional_tasks_is_optional_and_outside_the_headline():
    rows = row("CON-01", pri="P2", ms="M4", status="done")
    gates = GATES.replace("- [ ] M4-G1", "- [x] M4-G1")
    metrics = compute_metrics(parse_plan(make_plan(rows, gates)))
    m4 = next(m for m in metrics["milestones"] if m["id"] == "M4")
    assert m4["status"] == "complete" and m4["optional"]
    assert metrics["milestones_done"] == 0 and metrics["milestones_total"] == 3


def test_replace_block_is_idempotent_and_strict():
    text = "a\n<!-- X:START -->\nold\n<!-- X:END -->\nb\n"
    once = replace_block(text, "X", "new")
    assert once == "a\n<!-- X:START -->\nnew\n<!-- X:END -->\nb\n"
    assert replace_block(once, "X", "new") == once
    with pytest.raises(ValueError):
        replace_block("no markers", "X", "new")


def test_svgs_are_well_formed_and_reflect_the_plan():
    plan = parse_plan((ROOT / "PROJECT_PLAN.md").read_text(encoding="utf-8"))
    metrics = compute_metrics(plan)
    for svg in (
        badges_svg(metrics, None),
        badges_svg(metrics, {"last_7_days": 3, "total": 10}),
        progress_svg(metrics, None),
        taskmap_svg(plan),
        milestones_svg(metrics),
    ):
        ET.fromstring(svg)
    tiles = ET.fromstring(taskmap_svg(plan)).findall(".//{http://www.w3.org/2000/svg}title")
    assert len(tiles) == len(plan.tasks) + 1  # one title per tile plus the document title


def test_commit_activity_is_none_outside_git(tmp_path):
    assert commit_activity(tmp_path) is None


def test_cli_write_is_idempotent(tmp_path):
    shutil.copy(ROOT / "PROJECT_PLAN.md", tmp_path / "PROJECT_PLAN.md")
    readme = (
        "<!-- PROGRESS:START -->\n<!-- PROGRESS:END -->\n<!-- MILESTONES:START -->\n<!-- MILESTONES:END -->\n"
    )
    (tmp_path / "README.md").write_text(readme, encoding="utf-8")
    assert main(["--write", "--root", str(tmp_path)]) == 0
    first = (tmp_path / "README.md").read_text(encoding="utf-8")
    assert "task-map.svg" in first and "milestones.svg" in first
    assert main(["--write", "--root", str(tmp_path)]) == 0
    assert (tmp_path / "README.md").read_text(encoding="utf-8") == first
    assert {p.name for p in (tmp_path / "assets" / "status").iterdir()} == {
        "badges.svg",
        "progress.svg",
        "task-map.svg",
        "milestones.svg",
    }


def test_cli_fails_without_touching_readme_on_invalid_plan(tmp_path):
    (tmp_path / "PROJECT_PLAN.md").write_text(make_plan(row("CON-01", status="oops")), encoding="utf-8")
    original = "<!-- PROGRESS:START -->\nkeep\n<!-- PROGRESS:END -->\n<!-- MILESTONES:START -->\n<!-- MILESTONES:END -->\n"
    (tmp_path / "README.md").write_text(original, encoding="utf-8")
    assert main(["--write", "--root", str(tmp_path)]) == 1
    assert (tmp_path / "README.md").read_text(encoding="utf-8") == original
