import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_written():
    """Criterion: the agent writes /app/report.json as a JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    assert isinstance(_load(), dict), "/app/report.json is not a JSON object"


def test_total_requests():
    """Criterion: total_requests is the number of request lines in the log (6)."""
    assert _load()["total_requests"] == 6


def test_unique_ips():
    """Criterion: unique_ips is the number of distinct client IPs (3)."""
    assert _load()["unique_ips"] == 3


def test_top_path():
    """Criterion: top_path is the most requested path (/index.html)."""
    assert _load()["top_path"] == "/index.html"
