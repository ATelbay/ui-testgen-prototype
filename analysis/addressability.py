"""Locator addressability of actionable elements on the stored UI dumps.

For every actionable element (clickable, enabled, non-empty bounds) of each
snapshot in ``data/snapshots`` the script checks which kind of exact-match
locator, validated with ``IndexedValidator``, identifies it uniquely:

* ``own``    -- a conjunction of the element's own non-empty attributes
               (resource-id, text, content-desc, class);
* ``label``  -- no own locator exists, but a descendant carries a text or
               content-desc that is unique on the screen and lies inside the
               element's bounds (a label anchor, as in ``By.text(...)`` or
               ``hasDescendant``); a tap at the label's centre reaches the
               element;
* ``none``   -- neither kind of locator exists.

It also reports how often each attribute is filled and unique among all
nodes. Only the standard library is used; the output is deterministic.

    python analysis/addressability.py [--output results/analysis]
"""
import argparse
from itertools import combinations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from uitestgen.snapshot import load_snapshot  # noqa: E402
from uitestgen.validator import FOUND, IndexedValidator, Selector  # noqa: E402

ATTRIBUTES = ("resource_id", "text", "content_desc", "class_name")


def _inside(inner, outer):
    return (outer[0] <= inner[0] and outer[1] <= inner[1]
            and inner[2] <= outer[2] and inner[3] <= outer[3])


def _descendants(nodes, index):
    """Indices of all nodes in the subtree rooted at ``index`` (pre-order)."""
    depth = nodes[index].depth
    result = []
    for node in nodes[index + 1:]:
        if node.depth <= depth:
            break
        result.append(node.index)
    return result


def own_locator(nodes, validator, node):
    """Smallest conjunction of own attributes that finds only ``node``."""
    filled = [a for a in ATTRIBUTES if getattr(node, a)]
    for size in range(1, len(filled) + 1):
        for subset in combinations(filled, size):
            selector = Selector(**{a: getattr(node, a) for a in subset})
            result = validator.validate(selector)
            if result.status == FOUND and result.matches == (node.index,):
                return subset
    return None


def label_anchor(nodes, validator, node):
    """A unique text/content-desc of a descendant inside ``node``'s bounds."""
    for index in _descendants(nodes, node.index):
        child = nodes[index]
        if not child.visible or not _inside(child.bounds, node.bounds):
            continue
        for attribute in ("text", "content_desc"):
            value = getattr(child, attribute)
            if not value:
                continue
            result = validator.validate(Selector(**{attribute: value}))
            if result.status == FOUND:
                return attribute
    return None


def analyze_snapshot(path):
    nodes = load_snapshot(path)
    validator = IndexedValidator(nodes)
    actionable = [n for n in nodes if n.clickable and n.enabled and n.visible]
    kinds = {"own": 0, "label": 0, "none": 0}
    own_by_attribute = {}
    # For elements with an own-attribute locator: which single attributes are
    # unique on the screen (independent of the search order above).
    unique_single = {"resource_id": 0, "text": 0, "content_desc": 0,
                     "resource_id_and_content_desc": 0}
    for node in actionable:
        subset = own_locator(nodes, validator, node)
        if subset is not None:
            kinds["own"] += 1
            key = "+".join(subset)
            own_by_attribute[key] = own_by_attribute.get(key, 0) + 1
            unique = {a: bool(getattr(node, a)) and validator.validate(
                Selector(**{a: getattr(node, a)})).status == FOUND
                for a in ("resource_id", "text", "content_desc")}
            for a, flag in unique.items():
                unique_single[a] += flag
            unique_single["resource_id_and_content_desc"] += (
                unique["resource_id"] and unique["content_desc"])
        elif label_anchor(nodes, validator, node) is not None:
            kinds["label"] += 1
        else:
            kinds["none"] += 1

    attributes = {}
    for attribute in ("resource_id", "text", "content_desc"):
        values = [getattr(n, attribute) for n in nodes if getattr(n, attribute)]
        counts = {}
        for value in values:
            counts[value] = counts.get(value, 0) + 1
        attributes[attribute] = {
            "filled": len(values),
            "unique_nodes": sum(1 for v in values if counts[v] == 1),
            "most_repeated": max(counts.values()) if counts else 0,
        }
    return {
        "screen": path.stem,
        "nodes": len(nodes),
        "actionable": len(actionable),
        "addressable_by": kinds,
        "own_locator_attributes": dict(sorted(own_by_attribute.items())),
        "own_unique_single_attribute": unique_single,
        "attributes_all_nodes": attributes,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--snapshots", type=Path, default=ROOT / "data" / "snapshots")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "analysis")
    args = parser.parse_args(argv)

    screens = [analyze_snapshot(p) for p in sorted(args.snapshots.glob("*.xml"))]
    total = {"nodes": 0, "actionable": 0, "own": 0, "label": 0, "none": 0}
    filled = {a: {"filled": 0, "unique_nodes": 0} for a in ("resource_id", "text", "content_desc")}
    for s in screens:
        total["nodes"] += s["nodes"]
        total["actionable"] += s["actionable"]
        for kind, n in s["addressable_by"].items():
            total[kind] += n
        for attribute, stats in s["attributes_all_nodes"].items():
            filled[attribute]["filled"] += stats["filled"]
            filled[attribute]["unique_nodes"] += stats["unique_nodes"]
    unique_total = {}
    for s in screens:
        for key, n in s["own_unique_single_attribute"].items():
            unique_total[key] = unique_total.get(key, 0) + n
    report = {"screens": screens, "total": total, "attributes_total": filled,
              "own_unique_single_attribute_total": unique_total}

    args.output.mkdir(parents=True, exist_ok=True)
    out = args.output / "addressability.json"
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print("{:<14}{:>6}{:>11}{:>6}{:>7}{:>6}".format("screen", "nodes", "actionable", "own", "label", "none"))
    for s in screens:
        k = s["addressable_by"]
        print("{:<14}{:>6}{:>11}{:>6}{:>7}{:>6}".format(
            s["screen"], s["nodes"], s["actionable"], k["own"], k["label"], k["none"]))
    print("{:<14}{:>6}{:>11}{:>6}{:>7}{:>6}".format(
        "total", total["nodes"], total["actionable"], total["own"], total["label"], total["none"]))
    print("attributes over all nodes:", json.dumps(filled))
    print("unique single attributes of own-addressable elements:", json.dumps(unique_total))
    print("written:", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
