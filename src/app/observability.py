"""Структуроване JSON-логування та метрики сервісу в пам'яті."""

from __future__ import annotations

import json
import logging
import math
import sys
from contextvars import ContextVar
from datetime import UTC, datetime

request_id_var: ContextVar[str | None] = ContextVar("request_id", default=None)


class JsonFormatter(logging.Formatter):
    """Форматує кожен запис логу в один JSON-рядок із UTC-міткою часу."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, object] = {
            "ts": datetime.now(UTC).isoformat(),
            "level": record.levelname.lower(),
            "event": getattr(record, "event", record.getMessage()),
        }
        req_id = getattr(record, "request_id", None) or request_id_var.get()
        if req_id is not None:
            payload["request_id"] = req_id
        extra_fields = getattr(record, "fields", None)
        if isinstance(extra_fields, dict):
            payload.update(extra_fields)
        return json.dumps(payload, ensure_ascii=False)


def configure_logging(level_name: str = "info") -> logging.Logger:
    logger = logging.getLogger("app")
    logger.setLevel(getattr(logging, level_name.upper(), logging.INFO))
    logger.handlers.clear()
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    logger.addHandler(handler)
    logger.propagate = False
    return logger


class MetricsStore:
    """Лічильники запитів, 5xx-помилок, розбивки за кодами та p95 тривалості."""

    def __init__(self) -> None:
        self.requests_total = 0
        self.errors_total = 0
        self.status_codes: dict[str, int] = {}
        self._durations_ms: list[float] = []

    def record(self, status_code: int, duration_ms: float) -> None:
        self.requests_total += 1
        if status_code >= 500:
            self.errors_total += 1
        key = str(status_code)
        self.status_codes[key] = self.status_codes.get(key, 0) + 1
        self._durations_ms.append(duration_ms)

    def duration_ms_p95(self) -> float:
        if not self._durations_ms:
            return 0.0
        ordered = sorted(self._durations_ms)
        index = max(0, math.ceil(0.95 * len(ordered)) - 1)
        return round(ordered[index], 2)

    def snapshot(self) -> dict[str, object]:
        return {
            "requests_total": self.requests_total,
            "errors_total": self.errors_total,
            "status_codes": dict(sorted(self.status_codes.items())),
            "duration_ms_p95": self.duration_ms_p95(),
        }
