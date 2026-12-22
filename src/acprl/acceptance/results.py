"""Result types shared by acceptance checks."""

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field

type Measurement = float | int | str | bool | None


class Status(StrEnum):
    PASS = "PASS"  # noqa: S105 - a status, not a credential
    FAIL = "FAIL"
    WARN = "WARN"
    NOT_EVALUATED = "NOT_EVALUATED"


class Criterion(StrEnum):
    """The five Phase 0 acceptance criteria from section 34, plus supporting checks."""

    INFERENCE = "Local inference operational"
    STRUCTURED_OUTPUT = "Structured outputs validated"
    LIBRARIES = "Scientific libraries operational"
    MEMORY = "Memory usage measured"
    COMPUTE = "GPU and CPU capabilities documented"
    SERVICES = "State services operational (supporting)"
    SECURITY = "Local security posture (supporting)"


class Check(BaseModel):
    name: str
    criterion: Criterion
    status: Status
    detail: str
    measurements: dict[str, Measurement] = Field(default_factory=dict)


class AcceptanceReport(BaseModel):
    started_at: datetime
    finished_at: datetime
    git_commit: str | None
    git_dirty: bool | None
    dependency_lock_hash: str
    checks: list[Check]

    def status_of(self, criterion: Criterion) -> Status:
        """The worst status of a criterion's checks; partially evaluated criteria are WARN."""
        statuses = {check.status for check in self.checks if check.criterion is criterion}
        if Status.FAIL in statuses:
            return Status.FAIL
        if not statuses or statuses == {Status.NOT_EVALUATED}:
            return Status.NOT_EVALUATED
        return Status.PASS if statuses == {Status.PASS} else Status.WARN

    @property
    def accepted(self) -> bool:
        """True when nothing failed and every criterion was actually evaluated."""
        return all(
            self.status_of(criterion) in {Status.PASS, Status.WARN} for criterion in Criterion
        )
