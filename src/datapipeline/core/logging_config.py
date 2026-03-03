import sys
import time
from loguru import logger

# Requirement: Structured JSON logs with Request ID and Processing duration
logger.remove()
logger.add(
    sys.stdout,
    serialize=True,
    format="{time} {level} {message}",
    filter=lambda record: record["extra"].get("request_id") is not None,
)


class MetricsTracker:
    """Requirement: Implement metrics tracking module."""

    def __init__(self):
        self.start_time = time.time()
        self.row_count = 0

    def increment_rows(self, count: int):
        """Requirement: Row counters."""
        self.row_count += count

    def get_report(self):
        """Requirement: Processing duration."""
        duration = time.time() - self.start_time
        return {
            "duration_seconds": round(duration, 2),
            "total_rows": self.row_count,
            "rows_per_second": (
                round(self.row_count / duration, 2) if duration > 0 else 0
            ),
        }
