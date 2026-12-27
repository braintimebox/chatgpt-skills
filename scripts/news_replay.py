"""Offline NEWS comparison and optional local journal. No network or sender."""
import json
import sqlite3


def normalized(values):
    result = {}
    for name, value in values.items():
        key = name.strip().casefold()
        if not key or key in result:
            raise ValueError("ambiguous source")
        result[key] = value
    return result


def observe(previous, windows):
    """Compare ordered verified windows of {source: {canonical_id: revision}}.

    Callers must map incomplete windows to None, use a stable source set and
    reject stale windows upstream. Empty verified windows do not imply deletion.
    A first successful window seeds a source without flooding the reader.
    """
    previous, windows = normalized(previous), normalized(windows)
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
    """Require trusted ancestry per changed GitHub item, isolating stale heads."""
    previous = normalized(previous)
    state, changes, gaps = observe(previous, windows)
    accepted = []
    for source, item, head in changes:
        old = previous[source].get(item)
        if source == "github" and old is not None and comparisons.get(
                (item, old, head)) != "ahead":
            state[source][item] = old
            gaps.append(source)
        else:
            accepted.append((source, item, head))
    return state, accepted, sorted(set(gaps))


class Journal:
    """One local DB per scope. Use canonical upstream IDs and revisions across feeds."""

    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS checkpoint(
                id INTEGER PRIMARY KEY CHECK(id=1), body TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS events(
                item TEXT, rev TEXT, action TEXT, evidence TEXT, reason TEXT,
                receipt TEXT, PRIMARY KEY(item, rev));
            CREATE TABLE IF NOT EXISTS origins(
                item TEXT, rev TEXT, source TEXT, PRIMARY KEY(item, rev, source));
        """)

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.db.close()

    def ingest(self, windows, comparisons):
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            row = self.db.execute("SELECT body FROM checkpoint WHERE id=1").fetchone()
            prior = json.loads(row[0]) if row else {}
            if not row and not windows:
                raise ValueError("missing initial source list")
            state, changes, gaps = observe_github(prior, windows, comparisons)
            self.db.execute("INSERT OR REPLACE INTO checkpoint VALUES(1,?)",
                            (json.dumps(state),))
            created = []
            for source, item, rev in changes:
                if self.db.execute("INSERT OR IGNORE INTO events(item,rev) VALUES(?,?)",
                                   (item, rev)).rowcount:
                    created.append((item, rev))
                self.db.execute("INSERT OR IGNORE INTO origins VALUES(?,?,?)",
                                (item, rev, source))
        return created, gaps

    def pending(self):
        rows = self.db.execute("SELECT item,rev FROM events WHERE action IS NULL ORDER BY rowid")
        return [(item, rev, [r[0] for r in self.db.execute(
            "SELECT source FROM origins WHERE item=? AND rev=? ORDER BY source", (item, rev))])
                for item, rev in rows]

    def decide(self, item, rev, action, evidence, reason):
        if action not in ("test", "monitor", "skip") or not evidence.strip() or not reason.strip():
            raise ValueError("require decision, evidence and rationale")
        with self.db:
            if not self.db.execute("""UPDATE events SET action=?, evidence=?, reason=?
                    WHERE item=? AND rev=? AND action IS NULL""",
                    (action, evidence, reason, item, rev)).rowcount:
                raise ValueError("not pending")

    def ready(self):
        return self.db.execute("""SELECT item,rev FROM events WHERE action='test'
            AND receipt IS NULL ORDER BY rowid""").fetchall()

    def ack(self, item, rev, receipt):
        if not receipt.strip():
            raise ValueError("missing receipt")
        with self.db:
            return bool(self.db.execute("""UPDATE events SET receipt=? WHERE item=?
                AND rev=? AND action='test' AND receipt IS NULL""",
                (receipt, item, rev)).rowcount)
