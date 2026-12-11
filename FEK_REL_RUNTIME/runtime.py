"""Minimal executable FEK/REL lifecycle prototype.

This module enforces runtime immutability and workflow gates only. It does not
resolve source meaning, validate source authenticity, or prove semantic truth.
The event journal is in-memory and is not a durable audit store.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from hashlib import sha256
import json
from typing import Any, Mapping


def _canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


@dataclass(frozen=True)
class FEKSnapshot:
    """Immutable, hash-checked FEK payload for one runtime session."""

    canonical_payload: str
    digest: str

    @classmethod
    def create(cls, payload: Mapping[str, Any]) -> "FEKSnapshot":
        encoded = _canonical(dict(payload))
        return cls(encoded, sha256(encoded.encode("utf-8")).hexdigest())

    def verify_integrity(self) -> bool:
        return sha256(self.canonical_payload.encode("utf-8")).hexdigest() == self.digest

    def read(self) -> dict[str, Any]:
        if not self.verify_integrity():
            raise ValueError("FEK integrity check failed")
        return json.loads(self.canonical_payload)


@dataclass(frozen=True)
class RuntimeSession:
    """A run captures one FEK snapshot; no mutation API exists in this prototype."""

    run_id: str
    fek: FEKSnapshot

    @classmethod
    def start(cls, run_id: str, fek: FEKSnapshot) -> "RuntimeSession":
        if not run_id.strip():
            raise ValueError("run_id is required")
        if not fek.verify_integrity():
            raise ValueError("cannot lock an invalid FEK snapshot")
        return cls(run_id=run_id, fek=fek)


class RelationStatus(str, Enum):
    CANDIDATE = "candidate"
    VERIFIED = "verified"
    REJECTED = "rejected"


@dataclass(frozen=True)
class RELRelation:
    relation_id: str
    from_node: str
    to_node: str
    relation_type: str
    direction: str
    source_refs: tuple[str, ...] = ()
    status: RelationStatus = RelationStatus.CANDIDATE
    reviewer: str | None = None
    review_record_ref: str | None = None
    reviewed_at: str | None = None
    rejection_reason: str | None = None

    def verify(self, *, reviewer: str, review_record_ref: str,
               reviewed_at: str | None = None) -> "RELRelation":
        if self.status is not RelationStatus.CANDIDATE:
            raise ValueError("only candidate relations may enter review")
        if not self.source_refs or not all(ref.strip() for ref in self.source_refs):
            raise ValueError("source_refs are required before verification")
        if not reviewer.strip() or not review_record_ref.strip():
            raise ValueError("reviewer and review_record_ref are required")
        return RELRelation(
            relation_id=self.relation_id, from_node=self.from_node,
            to_node=self.to_node, relation_type=self.relation_type,
            direction=self.direction, source_refs=self.source_refs,
            status=RelationStatus.VERIFIED, reviewer=reviewer,
            review_record_ref=review_record_ref,
            reviewed_at=reviewed_at or datetime.now(timezone.utc).isoformat(),
        )

    def reject(self, *, reviewer: str, reason: str,
               reviewed_at: str | None = None) -> "RELRelation":
        if self.status is not RelationStatus.CANDIDATE:
            raise ValueError("only candidate relations may be rejected")
        if not reviewer.strip() or not reason.strip():
            raise ValueError("reviewer and rejection reason are required")
        return RELRelation(
            relation_id=self.relation_id, from_node=self.from_node,
            to_node=self.to_node, relation_type=self.relation_type,
            direction=self.direction, source_refs=self.source_refs,
            status=RelationStatus.REJECTED, reviewer=reviewer,
            reviewed_at=reviewed_at or datetime.now(timezone.utc).isoformat(),
            rejection_reason=reason,
        )


@dataclass(frozen=True)
class JournalEvent:
    sequence: int
    event_type: str
    payload_json: str
    previous_hash: str
    event_hash: str


class InMemoryEventJournal:
    """Append-only within process lifetime; hash chaining is tamper-evident, not durable."""

    GENESIS = "0" * 64

    def __init__(self) -> None:
        self._events: list[JournalEvent] = []

    @property
    def events(self) -> tuple[JournalEvent, ...]:
        return tuple(self._events)

    def append(self, event_type: str, payload: Mapping[str, Any]) -> JournalEvent:
        if not event_type.strip():
            raise ValueError("event_type is required")
        payload_json = _canonical(dict(payload))
        previous_hash = self._events[-1].event_hash if self._events else self.GENESIS
        sequence = len(self._events) + 1
        material = _canonical({
            "sequence": sequence,
            "event_type": event_type,
            "payload_json": payload_json,
            "previous_hash": previous_hash,
        })
        event_hash = sha256(material.encode("utf-8")).hexdigest()
        event = JournalEvent(sequence, event_type, payload_json, previous_hash, event_hash)
        self._events.append(event)
        return event

    def verify_chain(self) -> bool:
        previous_hash = self.GENESIS
        for expected_sequence, event in enumerate(self._events, start=1):
            if event.sequence != expected_sequence or event.previous_hash != previous_hash:
                return False
            material = _canonical({
                "sequence": event.sequence,
                "event_type": event.event_type,
                "payload_json": event.payload_json,
                "previous_hash": event.previous_hash,
            })
            expected_hash = sha256(material.encode("utf-8")).hexdigest()
            if event.event_hash != expected_hash:
                return False
            previous_hash = event.event_hash
        return True
