"""Typed models used by the diagnostics engine."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class HealthStatus(str, Enum):
    """Overall health states reported by diagnostics."""

    READY = "READY"
    DEGRADED = "DEGRADED"
    FAILED = "FAILED"


@dataclass(frozen=True)
class CheckResult:
    """Outcome of one component check."""

    component: str
    status: HealthStatus
    required: bool = True
    error_type: Optional[str] = None
    error_message: Optional[str] = None


@dataclass
class DiagnosticReport:
    """Combined health report for checked components."""

    status: HealthStatus
    checks: list[CheckResult] = field(default_factory=list)

    @property
    def ready(self) -> bool:
        """True only when every required component passed."""
        return self.status is HealthStatus.READY

    def to_dict(self) -> dict:
        """Return a JSON-friendly representation."""
        return {
            "status": self.status.value,
            "ready": self.ready,
            "checks": [
                {
                    "component": check.component,
                    "status": check.status.value,
                    "required": check.required,
                    "error_type": check.error_type,
                    "error_message": check.error_message,
                }
                for check in self.checks
            ],
        }
