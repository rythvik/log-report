import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Ground truth computed from the fixed environment/access.log (6 request lines):
#   /index.html x3, /about.html x2, /api/login x1 ; IPs {192.168.0.1, 192.168.0.2, 10.0.0.5}
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load():
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and is a JSON object with the required keys."""
    assert REPORT.exists(), "no /app/report.json found"
    data = _load()
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert {"total_requests", "unique_ips", "top_path"} <= data.keys()


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines in the log (6)."""
    assert _load()["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Criterion 3: unique_ips equals the count of distinct client IPs (3)."""
    assert _load()["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Criterion 4: top_path is the most-requested path (/index.html)."""
    assert _load()["top_path"] == EXPECTED_TOP_PATH
