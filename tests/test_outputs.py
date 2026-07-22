import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_criterion_1_total_requests():
    """Success criterion 1: total_requests matches the actual line count in access.log."""
    expected_total, _, _ = _expected()
    report = _load_report()
    assert report.get("total_requests") == expected_total


def test_criterion_2_unique_ips():
    """Success criterion 2: unique_ips matches the actual count of distinct client IPs."""
    _, expected_ips, _ = _expected()
    report = _load_report()
    assert report.get("unique_ips") == expected_ips


def test_criterion_3_top_path():
    """Success criterion 3: top_path matches the actual most-requested path."""
    _, _, expected_top = _expected()
    report = _load_report()
    assert report.get("top_path") == expected_top
