"""Pins the Python record to the cross-language contract in docs/LOG_FORMAT.md."""

from __future__ import annotations

import json
import logging
import re
from pathlib import Path

import applog

CORE_FIELDS = {"timestamp", "log_id", "level", "app", "run_id", "logger", "message"}
LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}


def test_record_satisfies_shared_contract(tmp_path: Path) -> None:
    log_path = tmp_path / "app.jsonl"
    applog.configure("contract-app", log_path=log_path)

    logging.getLogger("contract").warning("hello", extra={"k": 1})

    payload = json.loads(log_path.read_text().splitlines()[0])
    assert CORE_FIELDS <= payload.keys()
    assert payload["level"] in LEVELS
    assert re.fullmatch(r"[0-9a-f]{32}", payload["log_id"])
    assert re.fullmatch(r"[0-9a-f]{32}", payload["run_id"])
    # ISO-8601 with milliseconds and a numeric offset.
    assert re.fullmatch(
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}[+-]\d{2}:\d{2}",
        payload["timestamp"],
    )
    assert payload["extra"] == {"k": 1}


def test_exception_shape_matches_contract(tmp_path: Path) -> None:
    log_path = tmp_path / "app.jsonl"
    applog.configure("contract-app", log_path=log_path)

    try:
        raise ValueError("boom")
    except ValueError:
        logging.getLogger("contract").exception("failed")

    payload = json.loads(log_path.read_text().splitlines()[0])
    assert payload["level"] == "ERROR"
    assert {"type", "message", "traceback"} <= payload["exception"].keys()
    assert payload["exception"]["type"] == "ValueError"
