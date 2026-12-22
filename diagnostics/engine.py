"""Small, dependency-free startup diagnostics engine."""

from importlib import import_module
from typing import Iterable

from diagnostics.models import CheckResult, DiagnosticReport, HealthStatus


class DiagnosticsEngine:
    """Check Python modules and calculate an honest overall health state."""

    def check_import(self, module_name: str, *, required: bool = True) -> CheckResult:
        """Import a module and preserve its actual failure type and message."""
        try:
            import_module(module_name)
        except Exception as exc:
            return CheckResult(
                component=module_name,
                status=HealthStatus.FAILED if required else HealthStatus.DEGRADED,
                required=required,
                error_type=type(exc).__name__,
                error_message=str(exc) or type(exc).__name__,
            )

        return CheckResult(
            component=module_name,
            status=HealthStatus.READY,
            required=required,
        )

    def build_report(self, checks: Iterable[CheckResult]) -> DiagnosticReport:
        """Aggregate checks without ever marking a failed required check ready."""
        results = list(checks)

        if any(
            check.status is HealthStatus.FAILED and check.required
            for check in results
        ):
            status = HealthStatus.FAILED
        elif any(check.status is not HealthStatus.READY for check in results):
            status = HealthStatus.DEGRADED
        else:
            status = HealthStatus.READY

        return DiagnosticReport(status=status, checks=results)

    def run_import_checks(
        self, modules: Iterable[str], *, optional_modules: Iterable[str] = ()
    ) -> DiagnosticReport:
        """Check required and optional module imports."""
        optional = set(optional_modules)
        checks = [
            self.check_import(module, required=module not in optional)
            for module in modules
        ]
        return self.build_report(checks)
