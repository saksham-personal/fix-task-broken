"""Verifier for dynamo/log-report.

Each test corresponds to one numbered success criterion in instruction.md.
Expected values are recomputed independently from the raw log (not copied
from the reference solution's implementation) so a coincidental bug shared
between an agent's parser and the reference parser cannot slip through.
"""

import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def _ground_truth():
    ip_pattern = re.compile(r"^(\S+)")
    request_line_pattern = re.compile(r'"[A-Z]+\s+(\S+)\s+HTTP')

    ips = set()
    path_counts = Counter()
    total = 0

    for raw_line in LOG_PATH.read_text().splitlines():
        line = raw_line.strip()
        if not line:
            continue
        total += 1

        ip_match = ip_pattern.match(line)
        assert ip_match, f"could not parse client IP from line: {line!r}"
        ips.add(ip_match.group(1))

        request_match = request_line_pattern.search(line)
        assert request_match, f"could not parse request path from line: {line!r}"
        path_counts[request_match.group(1)] += 1

    top_path, _ = path_counts.most_common(1)[0]
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top_path,
    }


def test_criterion_1_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and holds a single JSON object."""
    report = _load_report()
    assert isinstance(report, dict)


def test_criterion_2_report_has_exact_schema():
    """Criterion 2: report has exactly total_requests, unique_ips, top_path."""
    report = _load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)


def test_criterion_3_report_values_match_the_log():
    """Criterion 3: reported values are correct for /app/access.log."""
    report = _load_report()
    expected = _ground_truth()
    assert report["total_requests"] == expected["total_requests"]
    assert report["unique_ips"] == expected["unique_ips"]
    assert report["top_path"] == expected["top_path"]
