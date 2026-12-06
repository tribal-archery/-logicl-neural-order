#!/usr/bin/env python3
"""Deterministic second-brain organizer.

This prototype groups records by explicit family and shared tags. It emits
candidate relations only; it never edits source records or claims to be AI.
"""
from __future__ import annotations
import argparse
import json
from collections import defaultdict
from pathlib import Path


def load_records(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("Input must be a JSON array of pattern records")
    seen = set()
    for record in data:
        pid = record.get("pattern_id")
        if not pid or pid in seen:
            raise ValueError(f"Missing or duplicate pattern_id: {pid!r}")
        seen.add(pid)
    return data


def organize(records):
    by_family = defaultdict(list)
    by_tag = defaultdict(list)
    for r in records:
        by_family[r.get("family", "unclassified")].append(r["pattern_id"])
        for tag in set(r.get("tags", [])):
            by_tag[tag].append(r["pattern_id"])

    clusters = [
        {"cluster_type": "family", "key": family, "members": sorted(ids)}
        for family, ids in sorted(by_family.items())
    ]
    clusters += [
        {"cluster_type": "shared_tag", "key": tag, "members": sorted(ids)}
        for tag, ids in sorted(by_tag.items()) if len(ids) > 1
    ]

    proposals = []
    ids = sorted(records, key=lambda x: x["pattern_id"])
    for i, left in enumerate(ids):
        for right in ids[i + 1:]:
            common = sorted(set(left.get("tags", [])) & set(right.get("tags", [])))
            if common:
                proposals.append({
                    "proposal_id": f"TAG-LINK::{left['pattern_id']}::{right['pattern_id']}",
                    "source_id": left["pattern_id"],
                    "target_id": right["pattern_id"],
                    "relation_type": "candidate_similarity",
                    "claim_state": "interpretation",
                    "shared_tags": common,
                    "evidence_anchor": None,
                    "status": "requires_human_review",
                    "reason": "Shared explicit tags are a retrieval cue, not proof of semantic identity."
                })

    unresolved = []
    for r in records:
        src = r.get("source", {})
        if src.get("anchor_status") != "verified":
            unresolved.append({
                "pattern_id": r["pattern_id"],
                "issue": "source_anchor_not_verified",
                "status": "LOCK"
            })

    return {
        "organizer": {
            "name": "deterministic-pattern-organizer",
            "version": "0.1.0",
            "mode": "rules-only",
            "is_ai_model": False
        },
        "input_count": len(records),
        "clusters": clusters,
        "candidate_relations": proposals,
        "source_review_queue": unresolved,
        "canonical_records_modified": 0
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    result = organize(load_records(Path(args.input)))
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "input_count": result["input_count"],
        "clusters": len(result["clusters"]),
        "candidate_relations": len(result["candidate_relations"]),
        "source_review_queue": len(result["source_review_queue"]),
        "canonical_records_modified": 0
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
