"""Deterministic Golem C1/C2 gate prototype.

This module implements only the bounded transition rules documented in
GOLEM_C1_C2/docs/ARCHITECTURE.md. It does not infer source truth.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any, Dict, List


BLOCKED = {
    "מתיבי", "רמינהי", "איבעיא להו", "מאי בינייהו",
    "לא צריכא", "תסתיים", "ופליג",
}
ACTIVE = {
    "מי אמר", "מני", "היכי תני", "היכי כתיב", "הא גופא קשיא",
    "מעיקרא", "השתא", "הדר ביה", "לא קשיא", "תריץ", "איכא דאמרי",
}


def _trace(gate: str, claims: List[Dict[str, Any]], before: List[dict],
           after: List[dict], result: str, operator: str) -> dict:
    return {
        "gate": gate,
        "operator": operator,
        "claim_ids": [c.get("claim_id") for c in claims],
        "source_refs": [deepcopy(c.get("source_refs", [])) for c in claims],
        "before": before,
        "after": after,
        "result": result,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


def _valid_sources(claim: Dict[str, Any]) -> bool:
    refs = claim.get("source_refs")
    if not isinstance(refs, list) or not refs:
        return False
    required = ("source_id", "edition_id", "locator", "revision_id")
    return all(isinstance(ref, dict) and all(ref.get(k) for k in required)
               for ref in refs)


def _error(code: str, operator: str, claims: List[dict], reason: str) -> dict:
    return {
        "result": code,
        "operator": operator,
        "claim_ids": [c.get("claim_id") for c in claims],
        "reason": reason,
        "transitions": [],
        "trace": [],
        "mutated": False,
    }


def evaluate_pair(claim_a: dict, claim_b: dict, operator: str = "הא גופא קשיא") -> dict:
    """Evaluate one pair under provenance -> C1 -> C2.

    Returns a new state/result; inputs are never mutated. P is never committed
    automatically. A later explicit K_RESOLVE_* / K_COMMIT controller action
    must be separately authorized and traced.
    """
    claims = [claim_a, claim_b]
    if operator in BLOCKED:
        return _error("E_SCOPE", operator, claims, "Operator is outside Golem C1/C2.")
    if operator not in ACTIVE:
        return _error("E_SCOPE", operator, claims, "Operator is not registered in the active set.")
    if operator != "הא גופא קשיא":
        return _error("E_OPERATOR_CONTEXT", operator, claims,
                      "This pair evaluator accepts only the conflict-marker operator; other active tokens require their dedicated handlers.")
    if not all(_valid_sources(c) for c in claims):
        return _error("E_PROVENANCE", operator, claims,
                      "Every claim requires source_id, edition_id, locator, and revision_id.")

    states = [deepcopy(c.get("state", {"T": "U", "P": 0, "A": 0, "V": 0}))
              for c in claims]
    before = deepcopy(states)
    traces = []

    # C1: only explicit, source-backed named authors can establish identity/difference.
    authors = [c.get("author", {}) for c in claims]
    named = all(a.get("status") == "named" and a.get("author_id") for a in authors)
    if not named:
        traces.append(_trace("C1", claims, before, states,
                             "UNRESOLVED_ATTRIBUTION", operator))
        return {
            "result": "UNRESOLVED_ATTRIBUTION", "states": states,
            "transitions": [], "trace": traces, "mutated": False,
        }

    if authors[0]["author_id"] != authors[1]["author_id"]:
        for s in states:
            s["A"] = 2
        traces.append(_trace("C1", claims, before, states,
                             "NO_DIRECT_CONTRADICTION", operator))
        return {
            "result": "NO_DIRECT_CONTRADICTION", "states": states,
            "transitions": [{"gate": "C1", "field": "A", "value": 2}],
            "trace": traces, "mutated": True,
            "note": "This closes only the same-author contradiction test; positions remain preserved.",
        }

    for s in states:
        s["A"] = 2
    c1_after = deepcopy(states)
    traces.append(_trace("C1", claims, before, c1_after, "PASS_TO_C2", operator))

    # C2: chronology must be explicit and source-referenced.
    stages = [c.get("stage", {}) for c in claims]
    explicit = all(st.get("status") == "explicit" and st.get("stage_id")
                   and st.get("chronology_refs") for st in stages)
    if not explicit:
        traces.append(_trace("C2", claims, c1_after, states,
                             "UNRESOLVED_TEMPORAL_STAGE", operator))
        return {
            "result": "UNRESOLVED_TEMPORAL_STAGE", "states": states,
            "transitions": [{"gate": "C1", "field": "A", "value": 2}],
            "trace": traces, "mutated": True,
        }

    retracted = any(bool(st.get("retraction")) for st in stages)
    different_stage = stages[0]["stage_id"] != stages[1]["stage_id"]
    for s in states:
        s["V"] = 2

    if different_stage or retracted:
        result = "REVISION"
    else:
        result = "ACTUAL_CONFLICT"

    traces.append(_trace("C2", claims, c1_after, states, result, operator))
    return {
        "result": result,
        "states": states,
        "transitions": [
            {"gate": "C1", "field": "A", "value": 2},
            {"gate": "C2", "field": "V", "value": 2},
        ],
        "trace": traces,
        "mutated": True,
        "commit_allowed": False,
        "note": "P remains unchanged; explicit resolution/commit is a separate traced action.",
    }
