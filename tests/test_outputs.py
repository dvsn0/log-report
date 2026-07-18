import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")


@pytest.fixture(scope="module")
def report():
    """Load the report. Assertions live in the tests below, not here."""
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_exists():
    """Instruction: write a summary report to /app/report.json."""
    assert REPORT_PATH.exists(), "no /app/report.json found"


def test_report_is_valid_json_object():
    """Instruction: the file holds valid JSON and nothing else, as a single object."""
    with REPORT_PATH.open() as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            pytest.fail(f"/app/report.json is not valid JSON: {e}")
    assert isinstance(data, dict), (
        f"report must be a single JSON object, got {type(data).__name__}"
    )


def test_report_keys(report):
    """Instruction: the object has exactly the three named keys."""
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests(report):
    """Instruction criterion 1: total_requests is an integer count of non-empty log lines."""
    value = report["total_requests"]
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"total_requests must be an integer, got {type(value).__name__}"
    )
    assert value == 6


def test_unique_ips(report):
    """Instruction criterion 2: unique_ips is an integer count of distinct client IPs."""
    value = report["unique_ips"]
    assert isinstance(value, int) and not isinstance(value, bool), (
        f"unique_ips must be an integer, got {type(value).__name__}"
    )
    assert value == 3


def test_top_path(report):
    """Instruction criterion 3: top_path is the string path requested most often."""
    value = report["top_path"]
    assert isinstance(value, str), f"top_path must be a string, got {type(value).__name__}"
    assert value == "/index.html"
