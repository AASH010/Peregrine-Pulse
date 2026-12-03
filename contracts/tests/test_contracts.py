"""Contract tests: schemas are valid, fixtures behave, and the status model is consistent."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

CONTRACTS = Path(__file__).resolve().parents[1]


def load(relative: str) -> dict:
    return json.loads((CONTRACTS / relative).read_text(encoding="utf-8"))


SCHEMAS = {
    "incident": load("incident/incident.schema.json"),
    "responder": load("responder/responder.schema.json"),
    "decision": load("decision/decision.schema.json"),
    "dispatch": load("dispatch/dispatch.schema.json"),
    "event": load("event/event.schema.json"),
}
STATES = load("states/transitions.json")
FIXTURES = sorted((CONTRACTS / "fixtures").glob("*.json"))


def errors_of(kind: str, document: dict) -> list:
    return list(Draft202012Validator(SCHEMAS[kind]).iter_errors(document))


def kind_of(path: Path) -> str:
    """Fixture names are `valid_<kind>[_note].json` or `invalid_<kind>[_note].json`."""
    return path.stem.split("_")[1]


# --- schemas and fixtures ---------------------------------------------------------------------


@pytest.mark.parametrize("kind", sorted(SCHEMAS))
def test_schemas_are_valid_and_share_one_version(kind):
    Draft202012Validator.check_schema(SCHEMAS[kind])
    assert SCHEMAS[kind]["properties"]["schema_version"] == {"const": STATES["version"]}


def test_every_fixture_belongs_to_a_known_schema():
    assert FIXTURES
    for path in FIXTURES:
        assert path.stem.split("_")[0] in ("valid", "invalid"), path.name
        assert kind_of(path) in SCHEMAS, path.name


def test_every_schema_has_a_valid_and_an_invalid_fixture():
    for kind in SCHEMAS:
        names = [p.stem for p in FIXTURES if kind_of(p) == kind]
        assert any(n.startswith("valid_") for n in names), kind
        assert any(n.startswith("invalid_") for n in names), kind


def test_valid_fixtures_pass():
    for path in FIXTURES:
        if path.stem.startswith("valid_"):
            assert errors_of(kind_of(path), json.loads(path.read_text(encoding="utf-8"))) == [], path.name


def test_invalid_fixtures_fail():
    for path in FIXTURES:
        if path.stem.startswith("invalid_"):
            assert errors_of(kind_of(path), json.loads(path.read_text(encoding="utf-8"))), path.name


def test_timestamps_must_look_like_rfc3339():
    incident = load("fixtures/valid_incident.json")
    incident["created_at"] = "yesterday"
    assert errors_of("incident", incident)


def test_simulated_flag_is_required_on_every_record():
    for kind in SCHEMAS:
        assert "simulated" in SCHEMAS[kind]["required"], kind


def test_a_location_without_a_usable_signal_is_expressible_but_never_guessed():
    document = load("fixtures/valid_incident_no_location_signal.json")
    assert errors_of("incident", document) == []
    assert document["location"]["method"] == "unknown"
    assert document["location"]["estimate"] is None


def test_every_location_records_method_estimate_confidence_and_timestamp():
    required = SCHEMAS["incident"]["properties"]["location"]["required"]
    assert {"method", "estimate", "confidence", "timestamp"} <= set(required)


def test_a_decision_must_explain_itself():
    decision = load("fixtures/valid_decision.json")
    assert {"reasons", "missing_data", "candidates", "excluded"} <= set(SCHEMAS["decision"]["required"])
    decision["reasons"] = []
    assert errors_of("decision", decision)


def test_a_dispatch_attempt_carries_an_idempotency_key():
    assert "idempotency_key" in SCHEMAS["dispatch"]["required"]


# --- schemas agree with the status model --------------------------------------------------------


def test_incident_status_enum_matches_the_status_model():
    assert SCHEMAS["incident"]["properties"]["status"]["enum"] == STATES["statuses"]


def test_dispatch_statuses_are_a_subset_of_the_status_model():
    assert set(SCHEMAS["dispatch"]["properties"]["status"]["enum"]) <= set(STATES["statuses"])


def test_timeout_and_escalated_are_event_types_and_not_statuses():
    event_types = set(SCHEMAS["event"]["properties"]["type"]["enum"])
    assert set(STATES["events"]) <= event_types
    assert not set(STATES["events"]) & set(STATES["statuses"])


# --- status model -------------------------------------------------------------------------------


def test_the_status_chain_is_the_agreed_one():
    assert STATES["statuses"] == [
        "RECEIVED",
        "TRIAGED",
        "DISPATCHED",
        "DELIVERED",
        "ACKNOWLEDGED",
        "ACCEPTED",
        "DECLINED",
        "ARRIVED",
        "CLOSED",
    ]


def test_transitions_reference_known_statuses_only():
    known = set(STATES["statuses"])
    assert set(STATES["transitions"]) == known
    for source, targets in STATES["transitions"].items():
        assert set(targets) <= known, source
    assert STATES["initial"] in known
    assert set(STATES["terminal"]) <= known


def test_terminal_statuses_have_no_outgoing_transitions_and_others_do():
    for state, targets in STATES["transitions"].items():
        assert (state in STATES["terminal"]) == (not targets), state


def _reachable(start: str) -> set[str]:
    seen, stack = set(), [start]
    while stack:
        node = stack.pop()
        if node not in seen:
            seen.add(node)
            stack.extend(STATES["transitions"][node])
    return seen


def test_every_status_is_reachable_from_the_initial_status():
    assert _reachable(STATES["initial"]) == set(STATES["statuses"])


def test_every_status_can_reach_a_terminal_status():
    terminal = set(STATES["terminal"])
    for state in STATES["statuses"]:
        assert _reachable(state) & terminal, state


def test_every_status_requires_evidence():
    assert set(STATES["evidence_required"]) == set(STATES["statuses"])
    assert all(STATES["evidence_required"].values())
    assert len(set(STATES["evidence_required"].values())) == len(STATES["statuses"])


def _sources_of(target: str) -> set[str]:
    return {s for s, t in STATES["transitions"].items() if target in t}


def test_dispatched_is_not_delivered():
    assert _sources_of("DELIVERED") == {"DISPATCHED"}
    assert STATES["evidence_required"]["DISPATCHED"] != STATES["evidence_required"]["DELIVERED"]


def test_delivery_may_be_unconfirmed_but_an_acknowledgment_needs_a_prior_dispatch():
    assert _sources_of("ACKNOWLEDGED") == {"DISPATCHED", "DELIVERED"}


def test_acknowledged_is_not_accepted():
    assert _sources_of("ACCEPTED") == {"ACKNOWLEDGED"}
    assert _sources_of("DECLINED") == {"ACKNOWLEDGED"}
    assert STATES["evidence_required"]["ACKNOWLEDGED"] != STATES["evidence_required"]["ACCEPTED"]


def test_nothing_is_dispatched_without_triage():
    assert _sources_of("DISPATCHED") == {"TRIAGED"}


def test_arrival_needs_an_accepted_response():
    assert _sources_of("ARRIVED") == {"ACCEPTED"}


@pytest.mark.parametrize("event", ["TIMEOUT", "ESCALATED"])
def test_events_apply_only_to_statuses_that_wait_for_a_response(event):
    waiting = {"DISPATCHED", "DELIVERED", "ACKNOWLEDGED"}
    assert set(STATES["events"][event]["applies_to"]) == waiting


def test_escalation_returns_the_incident_to_triage_through_a_legal_transition():
    escalated = STATES["events"]["ESCALATED"]
    assert escalated["status_effect"] == "TRIAGED"
    for state in escalated["applies_to"]:
        assert "TRIAGED" in STATES["transitions"][state], state


def test_a_timeout_alone_does_not_change_the_status():
    assert STATES["events"]["TIMEOUT"]["status_effect"] is None
