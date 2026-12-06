# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.1] - 2026-12-06

### Added

- `docs/LOG_FORMAT.md`: the cross-language log record contract shared with
  golang-applog and dart-applog, plus a test that pins the Python output to
  its core fields.

## [0.2.0] - 2026-11-04

### Added

- Every log line now includes a `log_id` field: a UUID4 hex string unique to
  each log event. The file and console copies of one event share the same
  `log_id`. A caller-supplied `extra={"log_id": ...}` stays under `extra` and
  cannot override it.

## [0.1.0] - 2026-10-27

### Added

- `applog` package: a reusable, structured JSON Lines logging module.
  Call `applog.configure(app_name)` once at startup; every module keeps
  using `logging.getLogger(__name__)`. Provides a `JsonFormatter`,
  run-ID correlation (`run_id_context`, `APPLOG_RUN_ID` propagation), a
  concurrency-safe `WatchedFileHandler`-based file handler designed for
  multiple processes appending to one shared log file, standardized
  exception/traceback formatting, and `APPLOG_*` environment variable
  configuration. Idempotent `configure()` — repeated calls never
  duplicate handlers or log lines.
- Unit tests (`tests/unit`) covering configuration precedence, idempotent
  setup, JSON formatter output, exception formatting, and run-ID context
  propagation.
- Integration test (`tests/integration/test_concurrent_writes.py`)
  exercising real multi-process concurrent writes to a shared log file.
- Usage examples: a single-file standalone script
  (`examples/standalone_script`) and a multi-module application
  (`examples/multi_module_app`) demonstrating configure-once,
  `getLogger(__name__)`-everywhere.

### Changed

- CI workflows and the pull request template, which were inherited from
  a Go project template, now run Python checks (`ruff`, `black --check`,
  `mypy`, `pytest`) instead of Go tooling.

## [0.0.0] - 2026-10-26

### Added

- Initial repository and project files using template.
