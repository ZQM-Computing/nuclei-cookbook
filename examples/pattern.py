#!/usr/bin/env python3
"""Flatten a Nuclei JSON finding into template/URL/severity.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"template-id":"http-title","matched-at":"https://example.test","info":{"severity":"info"}}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"template": data["template-id"], "url": data.get("matched-at", ""), "severity": data.get("info", {}).get("severity", "unknown")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
