"""
Observability: logging and simple metrics (in-memory).
In production, hook to ELK/Datadog/Prometheus.
"""
from typing import Dict, Any
import time
import json
import os

LOG_PATH = "project_logs.txt"

class Observability:
    def __init__(self):
        self.metrics = {"requests": 0, "errors": 0}
        # create/clear log file on init for demo safety
        with open(LOG_PATH, "a") as f:
            f.write(f"\n--- Observability started at {time.ctime()} ---\n")

    def log(self, level: str, message: str, extra: Dict[str, Any] = None):
        entry = {"ts": time.time(), "level": level, "message": message, "extra": extra or {}}
        with open(LOG_PATH, "a") as f:
            f.write(json.dumps(entry) + "\n")

    def incr(self, metric: str, amount: int = 1):
        self.metrics[metric] = self.metrics.get(metric, 0) + amount
