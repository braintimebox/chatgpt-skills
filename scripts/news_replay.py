"""Offline NEWS reference check. No network, persistence, execution or delivery."""


def observe(previous, windows):
    """Compare ordered verified windows of {source: {canonical_id: revision}}.

    Callers must map incomplete windows to None, use a stable source set and
    reject stale windows upstream. Empty verified windows do not imply deletion.
    A first successful window seeds a source without flooding the reader.
    """
    state = {name: dict(records) for name, records in previous.items()}
    changes, gaps = [], []
    for name in sorted(set(previous) | set(windows)):
        records = windows.get(name)
        if not isinstance(records, dict) or any(
            not isinstance(value, str) or not value.strip()
            for pair in records.items() for value in pair
        ):
            gaps.append(name)
            continue
        if name in previous:
            changes.extend((name, key, revision)
                           for key, revision in sorted(records.items())
                           if previous[name].get(key) != revision)
        state.setdefault(name, {}).update(records)
    return state, changes, gaps


def observe_github(previous, windows, comparisons):
    """Guard the github window with trusted GitHub compare results.

    Key each comparison by (item, baseline SHA, incoming SHA). Withhold the
    whole window on ambiguity, including force pushes, pending reconciliation.
    """
    incoming = windows.get("github")
    known = previous.get("github", {})
    if isinstance(incoming, dict):
        for item, head in incoming.items():
            if item not in known or head == known[item]:
                continue
            if (not isinstance(head, str) or
                    comparisons.get((item, known[item], head)) != "ahead"):
                windows = {**windows, "github": None}
                break
    return observe(previous, windows)
