"""Baseline files: adopt the rules on a large existing site without fixing every old page first.

A baseline records the findings that exist today. Later runs with ``--baseline`` hide those
findings and report only new ones. A finding is identified by its path, rule and matched text,
never by its line or column, so edits that move text up or down do not resurrect old findings.
Identical findings are counted: if a page had one banned character and now has two, the second
one is reported.
"""

from __future__ import annotations

import json
from collections import Counter
from typing import Dict, Iterable, List, Tuple

from agency_guardrails.model import Finding

VERSION = 1

Key = Tuple[str, str, str]


class BaselineError(ValueError):
    """The baseline file is missing, unreadable or not a guardrails baseline."""


def _key(finding: Finding) -> Key:
    return (finding.path.replace("\\", "/"), finding.rule_id, finding.match)


def render(findings: Iterable[Finding]) -> str:
    """Return the baseline JSON for these findings (stable order, one entry per distinct key)."""
    counts = Counter(_key(f) for f in findings)
    entries = [
        {"path": path, "rule": rule, "match": match, "count": counts[(path, rule, match)]}
        for (path, rule, match) in sorted(counts)
    ]
    return json.dumps({"version": VERSION, "findings": entries}, indent=2, ensure_ascii=False) + "\n"


def load(path: str) -> Counter:
    """Read a baseline file into a counter of finding keys."""
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except FileNotFoundError:
        raise BaselineError("baseline file not found: %s" % path)
    except (OSError, ValueError) as exc:
        raise BaselineError("cannot read baseline %s: %s" % (path, exc))
    if not isinstance(data, dict) or data.get("version") != VERSION or not isinstance(data.get("findings"), list):
        raise BaselineError("%s is not a guardrails baseline (version %d)" % (path, VERSION))
    known: Counter = Counter()
    for entry in data["findings"]:
        try:
            key = (str(entry["path"]), str(entry["rule"]), str(entry.get("match", "")))
            count = int(entry.get("count", 1))
        except (KeyError, TypeError, ValueError):
            raise BaselineError("%s has a malformed entry: %r" % (path, entry))
        known[key] += max(count, 0)
    return known


def filter_new(findings: List[Finding], known: Counter) -> Tuple[List[Finding], int]:
    """Drop findings covered by the baseline. Return (new findings, number hidden)."""
    budget: Dict[Key, int] = dict(known)
    new: List[Finding] = []
    hidden = 0
    for finding in sorted(findings, key=lambda f: f.sort_key()):
        key = _key(finding)
        if budget.get(key, 0) > 0:
            budget[key] -= 1
            hidden += 1
        else:
            new.append(finding)
    return new, hidden
