"""Trace summary tests: per-tool counts, durations, errors."""

from agent_ops import traces as traces_mod


def _record(tool, duration_ms, status="ok"):
    return {"kind": "trace", "tool": tool, "duration_ms": duration_ms,
            "status": status, "timestamp": "2026-11-30T00:00:00+00:00"}


def test_summarise_per_tool_stats():
    records = [
        _record("search", 100), _record("search", 300),
        _record("build", 4000, "error"), _record("build", 2000),
    ]
    out = traces_mod.summarise(records)
    assert out["total_calls"] == 4
    assert out["tools"]["search"] == {
        "calls": 2, "avg_duration_ms": 200.0, "max_duration_ms": 300,
        "errors": 0}
    assert out["tools"]["build"]["errors"] == 1
    assert out["tools"]["build"]["avg_duration_ms"] == 3000.0
    assert out["tools"]["build"]["max_duration_ms"] == 4000


def test_summarise_slowest_tool_is_highest_average():
    records = [_record("fast", 10), _record("slow", 5000), _record("slow", 100)]
    assert traces_mod.summarise(records)["slowest_tool"] == "slow"


def test_summarise_empty_store():
    out = traces_mod.summarise([])
    assert out == {"total_calls": 0, "tools": {}, "slowest_tool": None}


def test_summarise_ignores_non_trace_records():
    records = [_record("search", 100),
               {"kind": "cost", "model": "gpt-4o", "cost": 1.0}]
    assert traces_mod.summarise(records)["total_calls"] == 1
