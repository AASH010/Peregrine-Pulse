"""Parse and validate PROJECT_PLAN.md (the tracking source). Standard library only."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

TASK_ID = re.compile(r"^([A-Z]{3})-\d{2}$")
CONCEPT_ID = re.compile(r"^C\d{2}$")
MILESTONE_ID = re.compile(r"^M\d$")
GATE_LINE = re.compile(r"^- \[( |x|X)\] (M\d)-G(\d+) (.+)$")
PRIORITIES = ("P0", "P1", "P2")
STATUSES = ("todo", "doing", "blocked", "done")
TASK_COLUMNS = 8  # ID | Task | Owner | Pri | MS | Depends | Done when | Status
OWNERS = {
    "AI": "Member 1 — AI & Data Lead",
    "BE": "Member 2 — Backend & Cloud Lead",
    "FE": "Member 3 — Frontend & Product Lead",
    "MENTOR": "Mentor — Advisor",
}


@dataclass
class Task:
    id: str
    title: str
    owner: str
    pri: str
    ms: str
    deps: list[str]
    status: str
    line: int

    @property
    def prefix(self) -> str:
        return self.id.split("-")[0]

    @property
    def core(self) -> bool:
        return self.pri in ("P0", "P1")


@dataclass
class Concept:
    cid: str
    name: str
    prefix: str


@dataclass
class Milestone:
    id: str
    name: str
    objective: str


@dataclass
class Gate:
    ms: str
    num: int
    text: str
    checked: bool
    line: int


@dataclass
class Plan:
    tasks: list[Task] = field(default_factory=list)
    concepts: list[Concept] = field(default_factory=list)
    milestones: list[Milestone] = field(default_factory=list)
    gates: list[Gate] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_plan(text: str) -> Plan:
    """Extract tasks, concepts, milestones and gates from the plan text.

    Task prefixes come from the concept table, so identifiers that merely look like tasks
    (for example requirement IDs) are ignored unless their prefix is a declared concept.
    """
    plan = Plan()
    lines = text.split("\n")
    # First pass: the concept table defines which prefixes are task prefixes.
    for line in lines:
        if line.startswith("|"):
            cells = _cells(line)
            if CONCEPT_ID.match(cells[0]) and len(cells) == 3:
                plan.concepts.append(Concept(cells[0], cells[1], cells[2]))
    prefixes = {c.prefix for c in plan.concepts}
    # Second pass: tasks, milestones and gates.
    for number, line in enumerate(lines, start=1):
        gate = GATE_LINE.match(line)
        if gate:
            plan.gates.append(
                Gate(gate.group(2), int(gate.group(3)), gate.group(4), gate.group(1) != " ", number)
            )
            continue
        if not line.startswith("|"):
            continue
        cells = _cells(line)
        first = cells[0]
        task_match = TASK_ID.match(first)
        if task_match and task_match.group(1) in prefixes:
            if len(cells) != TASK_COLUMNS:
                plan.errors.append(
                    f"line {number}: task row {first} has {len(cells)} columns, expected {TASK_COLUMNS}"
                )
                continue
            deps = [] if cells[5] in ("—", "-", "") else [d.strip() for d in cells[5].split(",")]
            plan.tasks.append(Task(first, cells[1], cells[2], cells[3], cells[4], deps, cells[7], number))
        elif MILESTONE_ID.match(first) and len(cells) == 4:
            plan.milestones.append(Milestone(first, cells[1], cells[2]))
    return plan


def validate_plan(plan: Plan) -> list[str]:
    """Return a list of problems; an empty list means the plan satisfies the tracking contract."""
    errors = list(plan.errors)
    if not plan.tasks:
        errors.append("no task rows found")
    milestone_ids = {m.id for m in plan.milestones}
    if not milestone_ids:
        errors.append("no milestones found in the milestone table")
    seen_milestones: set[str] = set()
    for milestone in plan.milestones:
        if milestone.id in seen_milestones:
            errors.append(f"duplicate milestone {milestone.id}")
        seen_milestones.add(milestone.id)
    by_id: dict[str, Task] = {}
    for task in plan.tasks:
        if task.id in by_id:
            errors.append(f"line {task.line}: duplicate task id {task.id}")
        by_id[task.id] = task
        if task.owner not in OWNERS:
            errors.append(f"line {task.line}: {task.id} has invalid owner {task.owner!r}")
        if task.pri not in PRIORITIES:
            errors.append(f"line {task.line}: {task.id} has invalid priority {task.pri!r}")
        if task.ms not in milestone_ids:
            errors.append(f"line {task.line}: {task.id} has invalid milestone {task.ms!r}")
        if task.status not in STATUSES:
            errors.append(f"line {task.line}: {task.id} has invalid status {task.status!r}")
    concept_prefixes = {c.prefix for c in plan.concepts}
    for task in plan.tasks:
        if task.prefix not in concept_prefixes:
            errors.append(f"line {task.line}: {task.id} prefix is not in the concept table")
    for gate in plan.gates:
        if gate.ms not in milestone_ids:
            errors.append(f"line {gate.line}: gate refers to unknown milestone {gate.ms}")
    for task in plan.tasks:
        for dep in task.deps:
            other = by_id.get(dep)
            if other is None:
                errors.append(f"line {task.line}: {task.id} depends on unknown task {dep}")
                continue
            if (
                MILESTONE_ID.match(other.ms)
                and MILESTONE_ID.match(task.ms)
                and int(other.ms[1:]) > int(task.ms[1:])
            ):
                errors.append(
                    f"line {task.line}: {task.id} ({task.ms}) depends on {dep} in later milestone {other.ms}"
                )
            if other.pri == "P2" and task.pri != "P2":
                errors.append(f"line {task.line}: core task {task.id} depends on optional task {dep}")
    errors.extend(_cycles(by_id))
    return errors


def _cycles(by_id: dict[str, Task]) -> list[str]:
    found: list[str] = []
    state: dict[str, int] = {}

    def visit(node: str, path: list[str]) -> None:
        state[node] = 1
        for dep in by_id[node].deps:
            if dep not in by_id:
                continue
            if state.get(dep) == 1:
                found.append("dependency cycle: " + " -> ".join(path + [node, dep]))
            elif dep not in state:
                visit(dep, path + [node])
        state[node] = 2

    for node in by_id:
        if node not in state:
            visit(node, [])
    return found
