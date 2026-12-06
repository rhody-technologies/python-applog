# Shared log record contract

`applog` exists in three languages. They all emit the same JSON Lines record
so one forwarder can ship logs from every layer of a product.

| Language | Package |
|---|---|
| Python | [python-applog](https://github.com/rhody-technologies/python-applog) (this repo) |
| Go (`log/slog`) | [golang-applog](https://github.com/kevindowdy/golang-applog) |
| Dart / Flutter (`package:logging`) | [dart-applog](https://github.com/kevindowdy/dart-applog) |

The forwarder is [custom-datadog-log-forwarder](https://github.com/kevindowdy/custom-datadog-log-forwarder).

## Rules

1. One record is one line of UTF-8 JSON terminated by `\n`.
2. The terminal copy and the file copy of an event are the same bytes and
   share one `log_id`; the forwarder de-duplicates on `log_id`.
3. Keys are `snake_case`. Unknown keys are allowed; consumers ignore them.

## Core fields (always present)

| Field | Type | Notes |
|---|---|---|
| `timestamp` | string | ISO-8601, millisecond precision, numeric offset (`2026-10-27T14:30:52.294+00:00`). |
| `log_id` | string | UUID4, 32 lowercase hex characters, unique per event. |
| `level` | string | `DEBUG`, `INFO`, `WARNING`, `ERROR` or `CRITICAL`. |
| `app` | string | Application name. |
| `run_id` | string | UUID4 hex; one per process/launch unless overridden. |
| `logger` | string | Logger name. |
| `message` | string | Formatted message. |

## Optional fields

| Field | Type | Notes |
|---|---|---|
| `module`, `function`, `line` | string, string, int | Call site, where the runtime can provide it cheaply. |
| `pid` | int | Process id (omitted on web). |
| `thread` | string | Python only. |
| `extra` | object | Structured metadata supplied by the caller. |
| `exception` | object | `type`, `message` and a single-string `traceback`. |

## File naming

Daily-rolled implementations (Go, Dart) write `<app>_YYYYMMDD.jsonl`.
Point the forwarder at them with `LOG_FILE_NAME_PATTERN=<app>_20060102.jsonl`.
Timestamps and file dates are UTC by default; the forwarder host must use the
same time zone as the apps (or set `APPLOG_UTC=false` where supported).
Python writes to a single path today; a daily-rolled file is a possible
follow-up.
