"""File store: one JSON object per line (JSONL).

Every record has ``kind`` ("cost", "prompt" or "trace"), ``id`` and
``timestamp``; the rest of the fields depend on the kind. No server, no
database, no API key. The file is the ops log.
"""

import json
import secrets
from datetime import datetime, timedelta, timezone
from pathlib import Path


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _new_id() -> str:
    return secrets.token_hex(4)


def load_all(store_path: Path) -> list:
    """Return all records in file order. Missing file means no records."""
    if not store_path.exists():
        return []
    records = []
    for line in store_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        records.append(json.loads(line))
    return records


def append_record(store_path: Path, kind: str, **fields) -> dict:
    """Append one record of the given kind and return it."""
    record = {"id": _new_id(), "timestamp": _now_iso(), "kind": kind}
    record.update(fields)
    store_path.parent.mkdir(parents=True, exist_ok=True)
    with store_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


def recent(records: list, days) -> list:
    """Keep records from the last ``days`` days (None means all)."""
    if days is None:
        return list(records)
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    kept = []
    for r in records:
        try:
            ts = datetime.fromisoformat(str(r.get("timestamp", "")))
        except ValueError:
            continue
        if ts >= cutoff:
            kept.append(r)
    return kept
