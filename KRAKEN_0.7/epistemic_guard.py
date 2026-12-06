"""Deterministic epistemic guard for Kraken 0.7.

Neural scores may prioritize review, but they never decide whether a claim is
source-defined. Source adjudication and the operational gate are deterministic.
This module uses only the Python standard library.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from hashlib import sha256
from typing import Any, Literal, Mapping, Sequence
from uuid import uuid4

ClaimClass = Literal["semantics", "interpretation", "falsehood"]
GateOutcome = Literal["PASS", "FAIL", "LOCK"]
RelationKind = Literal[
    "semantic_relation",
    "interpretive_relation",
    "neural_transport",
    "containment",
    "convolution_lineage",
]


@dataclass(frozen=True)
class ClaimAssessment:
    claim_id: str
    epistemic_class: ClaimClass | None
    gate_outcome: GateOutcome
    reason: str
    source_ref: str | None
    boundary_ref: str | None


def assess_claim(
    *,
    claim_id: str,
    source_ref: str | None,
    boundary_ref: str | None,
    source_match: bool | None,
    boundary_violation: bool | None,
    is_inference: bool = False,
) -> ClaimAssessment:
    """Classify only from source/boundary checks, never from neural confidence.

    None means the relevant check is unavailable, not negative evidence.
    """
    if not source_ref or not boundary_ref or source_match is None or boundary_violation is None:
        return ClaimAssessment(
            claim_id, None, "LOCK",
            "Required source or boundary evidence is missing or unresolved.",
            source_ref, boundary_ref,
        )

    if boundary_violation is True or source_match is False:
        return ClaimAssessment(
            claim_id, "falsehood", "FAIL",
            "Claim contradicts the source or crosses its declared boundary.",
            source_ref, boundary_ref,
        )

    if is_inference:
        return ClaimAssessment(
            claim_id, "interpretation", "PASS",
            "The claim is an inference beyond the source's explicit statement.",
            source_ref, boundary_ref,
        )

    return ClaimAssessment(
        claim_id, "semantics", "PASS",
        "The claim is explicitly supported within the checked source boundary.",
        source_ref, boundary_ref,
    )


@dataclass(frozen=True)
class TypedRelation:
    relation_id: str
    source_node_id: str
    target_node_id: str
    kind: RelationKind
    source_ref: str | None = None
    source_validated: bool = False


def relation_is_semantic_evidence(relation: TypedRelation) -> bool:
    """Transport/containment/lineage never count as semantic evidence."""
    return (
        relation.kind == "semantic_relation"
        and relation.source_validated
        and bool(relation.source_ref)
    )


@dataclass
class AuditEvent:
    event_id: str
    event_type: str
    task_id: str
    machine_id: str
    subject_id: str
    timestamp: str
    parent_event_id: str | None = None
    source_refs: list[str] = field(default_factory=list)
    boundary_refs: list[str] = field(default_factory=list)
    payload: dict[str, Any] = field(default_factory=dict)


class EpistemicAudit:
    """Append-only in-memory trace. Persistence is supplied by the host runtime."""

    def __init__(self, task_id: str, machine_id: str = "kraken-0.7") -> None:
        self.task_id = task_id
        self.machine_id = machine_id
        self.events: list[AuditEvent] = []

    def record(
        self,
        event_type: str,
        subject_id: str,
        *,
        parent_event_id: str | None = None,
        source_refs: Sequence[str] = (),
        boundary_refs: Sequence[str] = (),
        payload: Mapping[str, Any] | None = None,
    ) -> AuditEvent:
        event = AuditEvent(
            event_id=str(uuid4()),
            event_type=event_type,
            task_id=self.task_id,
            machine_id=self.machine_id,
            subject_id=subject_id,
            timestamp=datetime.now(timezone.utc).isoformat(),
            parent_event_id=parent_event_id,
            source_refs=list(source_refs),
            boundary_refs=list(boundary_refs),
            payload=dict(payload or {}),
        )
        self.events.append(event)
        return event

    def record_convolution(
        self,
        output_structure_id: str,
        input_structure_ids: Sequence[str],
        *,
        operation_id: str,
        source_refs: Sequence[str],
        boundary_refs: Sequence[str],
        parent_event_id: str | None = None,
        depth: int | None = None,
    ) -> AuditEvent:
        if not input_structure_ids:
            raise ValueError("A convolution requires at least one input structure.")
        return self.record(
            "convolution_applied",
            output_structure_id,
            parent_event_id=parent_event_id,
            source_refs=source_refs,
            boundary_refs=boundary_refs,
            payload={
                "operation_id": operation_id,
                "input_structure_ids": list(input_structure_ids),
                "lineage_preserved": True,
                "depth_annotation": depth,
            },
        )

    def export(self) -> list[dict[str, Any]]:
        return [asdict(event) for event in self.events]

    def digest(self) -> str:
        canonical = repr(self.export()).encode("utf-8")
        return sha256(canonical).hexdigest()


def adjudicate_relation(relation: TypedRelation) -> GateOutcome:
    if relation.kind == "semantic_relation":
        return "PASS" if relation_is_semantic_evidence(relation) else "LOCK"
    if relation.kind == "interpretive_relation":
        return "PASS" if relation.source_ref else "LOCK"
    # A transport, containment, or lineage edge may be used operationally,
    # but cannot be traversed as evidence about meaning.
    return "LOCK"
