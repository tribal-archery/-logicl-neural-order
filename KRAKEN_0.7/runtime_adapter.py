"""Kraken 0.7 runtime adapter: neural signal + deterministic epistemic audit.

The super-meduzah output is retained as an auxiliary signal only. It cannot
promote a claim to semantics or override a source/boundary adjudication.
"""
from __future__ import annotations

from typing import Any, Mapping, Sequence

from .epistemic_assembly import EpistemicAssembly
from .epistemic_guard import EpistemicAudit, assess_claim


class KrakenEpistemicRuntime:
    def __init__(self, assembly: EpistemicAssembly, task_id: str,
                 machine_id: str = "kraken-0.7") -> None:
        self.assembly = assembly
        self.audit = EpistemicAudit(task_id=task_id, machine_id=machine_id)

    def evaluate(
        self,
        outputs_by_meduzah: Mapping[str, Mapping[str, Any]],
        claims: Sequence[Mapping[str, Any]],
    ) -> dict[str, Any]:
        # Neural compilation is observed and recorded, never treated as proof.
        neural = self.assembly.forward_from_outputs(outputs_by_meduzah)
        self.audit.record(
            "neural_cut_compiled",
            subject_id="epistemic-super-meduzah",
            payload={
                "selected_meduzot": list(self.assembly.selected_meduzot),
                "compiled_shape": list(neural["compiled_representation"].shape),
                "prototype_state_probabilities": (
                    neural["state_probabilities"].detach().cpu().tolist()
                ),
                "interpretation": "auxiliary model signal only; not source adjudication",
            },
        )

        assessments = []
        for claim in claims:
            assessment = assess_claim(
                claim_id=str(claim["claim_id"]),
                source_ref=claim.get("source_ref"),
                boundary_ref=claim.get("boundary_ref"),
                source_match=claim.get("source_match"),
                boundary_violation=claim.get("boundary_violation"),
                is_inference=bool(claim.get("is_inference", False)),
            )
            assessments.append(assessment)
            self.audit.record(
                "claim_adjudicated",
                subject_id=assessment.claim_id,
                source_refs=[assessment.source_ref] if assessment.source_ref else [],
                boundary_refs=[assessment.boundary_ref] if assessment.boundary_ref else [],
                payload={
                    "epistemic_class": assessment.epistemic_class,
                    "gate_outcome": assessment.gate_outcome,
                    "reason": assessment.reason,
                },
            )

        return {
            "neural_signal": {
                "compiled_representation": neural["compiled_representation"],
                "prototype_state_probabilities": neural["state_probabilities"],
                "is_authoritative": False,
            },
            "claim_assessments": [
                {
                    "claim_id": item.claim_id,
                    "epistemic_class": item.epistemic_class,
                    "gate_outcome": item.gate_outcome,
                    "reason": item.reason,
                    "source_ref": item.source_ref,
                    "boundary_ref": item.boundary_ref,
                }
                for item in assessments
            ],
            "audit_events": self.audit.export(),
            "audit_digest": self.audit.digest(),
        }
