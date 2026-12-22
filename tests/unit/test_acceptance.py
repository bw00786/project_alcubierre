from datetime import UTC, datetime

import pytest

from acprl.acceptance.model import parse_answer
from acprl.acceptance.phase0 import render_report
from acprl.acceptance.results import AcceptanceReport, Check, Criterion, Status


def report(statuses):
    now = datetime.now(UTC)
    return AcceptanceReport(
        started_at=now,
        finished_at=now,
        git_commit=None,
        git_dirty=None,
        dependency_lock_hash="0",
        checks=[
            Check(name=f"check-{index}", criterion=criterion, status=status, detail="a|b")
            for index, (criterion, status) in enumerate(statuses)
        ],
    )


ALL_PASS = [(criterion, Status.PASS) for criterion in Criterion]


def test_acceptance_requires_every_criterion_to_be_evaluated():
    assert report(ALL_PASS).accepted
    assert not report(ALL_PASS[1:]).accepted
    assert not report([*ALL_PASS[1:], (Criterion.INFERENCE, Status.NOT_EVALUATED)]).accepted
    assert not report([*ALL_PASS, (Criterion.MEMORY, Status.FAIL)]).accepted


def test_partly_evaluated_criterion_is_flagged_not_hidden():
    partial = report([*ALL_PASS, (Criterion.LIBRARIES, Status.NOT_EVALUATED)])
    assert partial.accepted
    assert partial.status_of(Criterion.LIBRARIES) is Status.WARN
    assert "NOT_EVALUATED" in render_report(partial)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("so 5.\nANSWER: 12", 12.0),
        ("ANSWER: 1\nrevised ANSWER: -1.2", -1.2),
        ("**ANSWER: 3/4**", 0.75),
        ("ANSWER: 1/0", None),
        ("the answer is 12", None),
    ],
)
def test_parse_answer(text, expected):
    assert parse_answer(text) == expected
