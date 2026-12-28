#!/usr/bin/env python3
"""Probe this repository's model against the pinned upstream OpenDEA metamodel.

Usage:
    probe_conformance.py UPSTREAM_METAMODEL.yaml LOCAL_MODEL.yaml [LOCAL_MODEL.yaml ...]

Exit codes:
    0  no errors found (warnings may be printed)
    1  conformance defects found
    2  the probe could not run (parse failure, missing dependency)

What it checks, against the upstream TABLES and not the upstream prose:

  1. Entity resolution. Every upstream-prefixed entity id the local model
     references must exist in the upstream entity set. A near-miss name is a
     defect, not a near-miss: dea:Metric and dea:PerformanceMetric are
     different entities and only one of them exists.

  2. Specialisation admissibility. A local entity's base must exist upstream
     AND be an admissible source of the upstream specialisation relation. The
     type lists are not symmetric: a base that is only a legal TARGET is not a
     legal source.

  3. Specialisation chain. The ancestry must terminate at an upstream root
     that exists. The chain is followed through the local model's declared
     ancestry and through upstream entity records.

  4. Relationship admissibility and direction. The upstream relationship must
     admit the local source in its own `source.types` list and the local
     target in its own `target.types` list. A local entity is admitted wherever
     one of its ancestors is admitted, because upstream type lists are written
     in terms of upstream roots.

  5. Relationship target resolution. Every upstream-prefixed relationship target
     must exist upstream.

  6. Path admissibility. For a two-hop path, each hop must be admissible at
     that hop's upstream relationship, and the intermediate must be admitted as
     the target of the first hop and the source of the second.

The upstream metamodel is fetched at the tag pinned in metamodel-pointer.yaml
and cached locally, so a run is reproducible and does not depend on a moving
branch head.
"""
from __future__ import annotations

import pathlib
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")


def norm(token: str) -> str:
    """Fold an identifier fragment to a comparison key.

    'dea:measured-by' and 'de:measuredBy' both fold to 'measuredby'.
    """
    return re.sub(r"[^a-z0-9]", "", str(token).split(":")[-1].lower())


def as_list(value):
    if value is None:
        return []
    if isinstance(value, (list, tuple, set)):
        return list(value)
    return [value]


def load(path: str):
    return yaml.safe_load(pathlib.Path(path).read_text(encoding="utf-8")) or {}


def rel_types(rel, side):
    return set(rel.get(side, {}).get("types", []) or [])


def upstream_chain(entity_id, upstream_ent):
    """Upstream ancestors of an upstream entity, following its specializes."""
    seen = set()
    frontier = as_list(upstream_ent.get(entity_id, {}).get("specializes"))
    while frontier:
        base = frontier.pop()
        if base in seen or not base:
            continue
        seen.add(base)
        frontier.extend(as_list(upstream_ent.get(base, {}).get("specializes")))
    return seen


class Model:
    """The local model's entities, ancestry and relationships, unified."""

    def __init__(self, paths):
        self.entities = {}
        self.ancestry = {}
        self.relationships = []
        self.paths = []
        self.sources = {}
        for path in paths:
            data = load(path)
            for ent in data.get("entities") or []:
                if not isinstance(ent, dict) or not ent.get("id"):
                    continue
                eid = ent["id"]
                self.entities[eid] = ent
                self.sources[eid] = path
                anc = set(as_list(ent.get("specialization_ancestry")))
                anc.update(as_list(ent.get("specializes")))
                # A profile-level refinement is not a core specialisation, but it
                # is a declared part of the entity's upstream ancestry and the
                # upstream relations are written against it.
                ref = ent.get("agent_refinement")
                if ref:
                    anc.add(ref)
                self.ancestry[eid] = anc
            for rel in data.get("relationships") or []:
                if isinstance(rel, dict):
                    rel["_file"] = path
                    self.relationships.append(rel)
            for rel in data.get("reverse_relationships") or []:
                if isinstance(rel, dict):
                    rel["_file"] = path
                    self.relationships.append(rel)
            for p in data.get("derived_paths") or []:
                if isinstance(p, dict):
                    p["_file"] = path
                    self.paths.append(p)

    def ancestors(self, entity_id, upstream_ent):
        """Local and upstream ancestors of a local entity id."""
        if entity_id in upstream_ent:
            return upstream_chain(entity_id, upstream_ent)
        seen = set()
        frontier = list(self.ancestry.get(entity_id, []))
        while frontier:
            base = frontier.pop()
            if base in seen:
                continue
            seen.add(base)
            frontier.extend(self.ancestry.get(base, []))
            frontier.extend(upstream_chain(base, upstream_ent))
        return seen


def build_rel_index(upstream_rel):
    index = {}
    for rid, rel in upstream_rel.items():
        index.setdefault(norm(rid), rel)
    for rid, rel in upstream_rel.items():
        name = rel.get("name")
        if name:
            index.setdefault(norm(name), rel)
    return index


def specialisation_rel(upstream_rel):
    for rid, rel in upstream_rel.items():
        if rid.split(":")[-1].lower() in ("specializes", "specialisation", "specialization"):
            return rid, rel
    return None, None


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2

    upstream_path, local_paths = argv[1], argv[2:]
    try:
        upstream = load(upstream_path)
    except Exception as exc:
        print(f"cannot parse upstream {upstream_path}: {exc}")
        return 2

    upstream_ent = {e.get("id"): e for e in (upstream.get("entities") or []) if e.get("id")}
    upstream_rel = {r.get("id"): r for r in (upstream.get("relationships") or []) if r.get("id")}
    if not upstream_ent:
        print(f"upstream {upstream_path} exposes no entities; cannot probe")
        return 2

    rel_index = build_rel_index(upstream_rel)
    spec_rid, spec_rel = specialisation_rel(upstream_rel)
    spec_source_types = rel_types(spec_rel, "source") if spec_rel else set()
    spec_target_types = rel_types(spec_rel, "target") if spec_rel else set()

    model = Model(local_paths)
    errors: list[str] = []
    warnings: list[str] = []

    # Probe 1 - entity resolution
    for eid in sorted(model.entities):
        for ref in [eid] + sorted(model.ancestry.get(eid, [])):
            if ":" not in str(ref):
                continue
            if str(ref).split(":")[0] != "dea":
                continue
            if ref not in upstream_ent:
                errors.append(
                    f"{model.sources[eid]}: entity {eid} references {ref}, "
                    f"which is not an upstream entity"
                )

    # Probe 2 and 3 - specialisation admissibility and chain
    #
    # Direction follows the upstream definition of dea:specializes: "The source
    # is a more specific form of the target". So for a local entity L that
    # specialises B:
    #
    #   L is the SOURCE, the more specific side. L is admissible as a source
    #   when L's upstream ancestry contains a type the relationship admits as a
    #   source. A local extension is admitted through its ancestry.
    #
    #   B is the TARGET, the more general side. B is admissible as a target
    #   when the relationship admits B, or an ancestor of B, as a target.
    #
    # This reading is the one the upstream itself uses: its agentic profile
    # asserts that dea:Agent specialises dea:Actor, with dea:Agent admitted as
    # a source and dea:Actor admitted as a target. Reading the lists the other
    # way round would reject the upstream's own assertion.
    for eid in sorted(model.entities):
        bases = as_list(model.entities[eid].get("specializes"))
        anc = model.ancestors(eid, upstream_ent)
        for base in bases:
            if base not in upstream_ent:
                errors.append(f"{model.sources[eid]}: {eid} specialises unknown base {base}")
                continue
            if spec_rel:
                if spec_source_types and not (anc & spec_source_types):
                    errors.append(
                        f"{model.sources[eid]}: {eid} specialises {base}, but {eid} is "
                        f"not an admissible source of {spec_rid}: its ancestry "
                        f"{sorted(anc)} contains none of {sorted(spec_source_types)}"
                    )
                base_anc = {base} | upstream_chain(base, upstream_ent)
                if spec_target_types and not (base_anc & spec_target_types):
                    errors.append(
                        f"{model.sources[eid]}: {eid} specialises {base}, but {base} is "
                        f"not an admissible target of {spec_rid} "
                        f"(targets: {sorted(spec_target_types)})"
                    )
        # The declared ancestry must terminate at an upstream root.
        for anc_id in sorted(model.ancestry.get(eid, [])):
            if str(anc_id).split(":")[0] == "dea" and anc_id not in upstream_ent:
                errors.append(
                    f"{model.sources[eid]}: {eid} declares ancestry {anc_id}, "
                    f"which is not an upstream entity"
                )

    # Probes 4 and 5 - relationship admissibility, direction and target resolution
    for rel in model.relationships:
        label = rel.get("id") or rel.get("name") or "<unnamed>"
        path = rel.get("_file")
        source = rel.get("source")
        target = rel.get("target")

        if ":" in str(target) and str(target).split(":")[0] == "dea":
            if target not in upstream_ent:
                errors.append(
                    f"{path}: relationship {label} targets {target}, "
                    f"which is not an upstream entity"
                )

        upstream_rel_rec = rel_index.get(norm(rel.get("upstream_relationship")))
        if upstream_rel_rec is None:
            upstream_rel_rec = rel_index.get(norm(rel.get("name"))) or rel_index.get(norm(label))
        if upstream_rel_rec is None:
            errors.append(
                f"{path}: relationship {label} does not resolve to an upstream relationship"
            )
            continue

        if not source or not target:
            continue

        src_ids = {source} | model.ancestors(source, upstream_ent)
        tgt_ids = {target} | model.ancestors(target, upstream_ent)

        if source not in upstream_ent and not (src_ids & set(upstream_ent)):
            errors.append(
                f"{path}: relationship {label} has local source {source} "
                f"with no upstream ancestry"
            )
            continue
        if target not in upstream_ent and not (tgt_ids & set(upstream_ent)):
            errors.append(
                f"{path}: relationship {label} has local target {target} "
                f"with no upstream ancestry"
            )
            continue

        src_types = rel_types(upstream_rel_rec, "source")
        tgt_types = rel_types(upstream_rel_rec, "target")
        if src_types and not (src_ids & src_types):
            errors.append(
                f"{path}: relationship {label} is inadmissible: source "
                f"{source} is not admitted by {upstream_rel_rec.get('id')} "
                f"(sources: {sorted(src_types)})"
            )
        if tgt_types and not (tgt_ids & tgt_types):
            errors.append(
                f"{path}: relationship {label} is inadmissible: target "
                f"{target} is not admitted by {upstream_rel_rec.get('id')} "
                f"(targets: {sorted(tgt_types)})"
            )

    # Probe 6 - path admissibility
    #
    # A path is a sequence of hops. Each hop names an upstream relationship and
    # the entities at its ends. The first hop starts at the path's `from`, the
    # last hop ends at the path's `to`, and each hop's target is the next hop's
    # source. Every hop must be admissible at its own upstream relationship.
    local_by_id = {r.get("id"): r for r in model.relationships if r.get("id")}
    for path_def in model.paths:
        label = path_def.get("id") or "<unnamed>"
        path = path_def.get("_file")
        hops = path_def.get("hops") or []
        if not hops:
            warnings.append(f"{path}: path {label} declares no hops")
            continue
        for idx, hop in enumerate(hops):
            hop_source = hop.get("source")
            hop_target = hop.get("target")
            upstream_id = hop.get("upstream_relationship")
            rec = rel_index.get(norm(upstream_id)) if upstream_id else None
            if rec is None:
                errors.append(
                    f"{path}: path {label} hop {idx + 1} does not resolve to an "
                    f"upstream relationship"
                )
                continue
            src_types = rel_types(rec, "source")
            tgt_types = rel_types(rec, "target")
            if hop_source:
                src_ids = {hop_source} | model.ancestors(hop_source, upstream_ent)
                if src_types and not (src_ids & src_types):
                    errors.append(
                        f"{path}: path {label} hop {idx + 1} is inadmissible: "
                        f"{hop_source} is not admitted by {rec.get('id')} "
                        f"(sources: {sorted(src_types)})"
                    )
            if hop_target:
                tgt_ids = {hop_target} | model.ancestors(hop_target, upstream_ent)
                if tgt_types and not (tgt_ids & tgt_types):
                    errors.append(
                        f"{path}: path {label} hop {idx + 1} is inadmissible: "
                        f"{hop_target} is not admitted by {rec.get('id')} "
                        f"(targets: {sorted(tgt_types)})"
                    )
            # Chain continuity: this hop's target must be the next hop's source.
            if idx + 1 < len(hops):
                nxt = hops[idx + 1]
                if hop_target and nxt.get("source") and hop_target != nxt.get("source"):
                    errors.append(
                        f"{path}: path {label} is not continuous: hop {idx + 1} "
                        f"ends at {hop_target} but hop {idx + 2} starts at "
                        f"{nxt.get('source')}"
                    )
        # The path endpoint must resolve upstream.
        endpoint = path_def.get("to")
        if ":" in str(endpoint) and str(endpoint).split(":")[0] == "dea":
            if endpoint not in upstream_ent:
                errors.append(
                    f"{path}: path {label} ends at {endpoint}, which is not an upstream entity"
                )

    for warn in warnings:
        print(f"WARN  {warn}")
    for err in errors:
        print(f"ERROR {err}")

    if errors:
        print(f"FAILED: {len(errors)} conformance defect(s), {len(warnings)} warning(s)")
        return 1
    print(f"OK: no conformance defects, {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
