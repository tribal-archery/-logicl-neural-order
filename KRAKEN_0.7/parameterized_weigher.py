"""Transparent, domain-parameterized evidence weighing for Kraken 0.7.

This module is a deterministic reference layer, not a trained neural model.
It keeps source adjudication separate from profile-relative evidence weighting:
- claim_state is supplied by the source-boundary auditor and is never inferred here;
- parameter weights are supplied per domain/task (there is no universal profile);
- missing evidence or unresolved source boundaries produce LOCK / אי-ידיעה;
- the numeric diagnostic is not a truth score or calibrated confidence.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Literal

ClaimState = Literal["סמנטיקה", "פרשנות", "שקר"]
SourceBoundaryStatus = Literal["valid", "contradicted", "unresolved"]
KnowledgeStatus = Literal["ידיעה", "אי-ידיעה"]
GateStatus = Literal["PASS", "LOCK"]


@dataclass(frozen=True)
class ParameterProfile:
    """A task/domain-specific set of weights; never treated as universal."""
    profile_id: str
    domain_id: str
    weights: Mapping[str, float]
    required_criteria: tuple[str, ...]
    minimum_coverage: float = 1.0

    def __post_init__(self) -> None:
        if not self.profile_id.strip() or not self.domain_id.strip():
            raise ValueError("profile_id and domain_id must be non-empty")
        if not self.weights:
            raise ValueError("a profile must define at least one criterion weight")
        if any(not key for key in self.weights):
            raise ValueError("criterion names must be non-empty")
        if any(value < 0 for value in self.weights.values()):
            raise ValueError("criterion weights must be non-negative")
        if sum(self.weights.values()) <= 0:
            raise ValueError("at least one criterion weight must be positive")
        if not 0.0 <= self.minimum_coverage <= 1.0:
            raise ValueError("minimum_coverage must be between 0 and 1")
        if any(key not in self.weights for key in self.required_criteria):
            raise ValueError("every required criterion must have a profile weight")


@dataclass(frozen=True)
class WeighingInput:
    claim_id: str
    claim_state: ClaimState
    source_boundary_status: SourceBoundaryStatus
    evidence: Mapping[str, float]
    source_refs: tuple[str, ...] = ()


@dataclass(frozen=True)
class WeighingResult:
    claim_id: str
    claim_state: ClaimState
    knowledge_status: KnowledgeStatus
    gate_status: GateStatus
    profile_id: str
    domain_id: str
    weighted_diagnostic: float | None
    contributions: Mapping[str, float]
    missing_criteria: tuple[str, ...]
    source_refs: tuple[str, ...]
    explanation: str


class ParameterizedWeigher:
    """Applies one explicit profile without deciding source semantics."""

    CLAIM_STATES = {"סמנטיקה", "פרשנות", "שקר"}
    BOUNDARY_STATES = {"valid", "contradicted", "unresolved"}

    def evaluate(
        self, item: WeighingInput, profile: ParameterProfile
    ) -> WeighingResult:
        if item.claim_state not in self.CLAIM_STATES:
            raise ValueError("claim_state must be סמנטיקה / פרשנות / שקר")
        if item.source_boundary_status not in self.BOUNDARY_STATES:
            raise ValueError("unknown source boundary status")
        if not item.claim_id.strip():
            raise ValueError("claim_id must be non-empty")

        for name, value in item.evidence.items():
            if name not in profile.weights:
                continue
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"evidence value for {name!r} must be in [0, 1]")

        present = {
            key: value for key, value in item.evidence.items()
            if key in profile.weights
        }
        missing = tuple(
            key for key in profile.required_criteria if key not in present
        )
        available_weight = sum(profile.weights[key] for key in present)
        total_weight = sum(profile.weights.values())
        coverage = available_weight / total_weight if total_weight else 0.0

        contributions = {
            key: present[key] * profile.weights[key]
            for key in present
        }
        diagnostic = (
            sum(contributions.values()) / available_weight
            if available_weight > 0 else None
        )

        complete = (
            not missing
            and coverage >= profile.minimum_coverage
            and bool(item.source_refs)
            and item.source_boundary_status != "unresolved"
        )
        if complete:
            knowledge: KnowledgeStatus = "ידיעה"
            gate: GateStatus = "PASS"
            explanation = (
                "Source boundary is resolved and the profile's required evidence "
                "is present. The diagnostic is profile-relative, not a truth score."
            )
        else:
            knowledge = "אי-ידיעה"
            gate = "LOCK"
            reasons = []
            if item.source_boundary_status == "unresolved":
                reasons.append("source boundary unresolved")
            if not item.source_refs:
                reasons.append("no source references")
            if missing:
                reasons.append("missing required criteria: " + ", ".join(missing))
            if coverage < profile.minimum_coverage:
                reasons.append("profile evidence coverage below minimum")
            explanation = "LOCK: " + "; ".join(reasons)

        return WeighingResult(
            claim_id=item.claim_id,
            claim_state=item.claim_state,
            knowledge_status=knowledge,
            gate_status=gate,
            profile_id=profile.profile_id,
            domain_id=profile.domain_id,
            weighted_diagnostic=diagnostic,
            contributions=contributions,
            missing_criteria=missing,
            source_refs=item.source_refs,
            explanation=explanation,
        )
