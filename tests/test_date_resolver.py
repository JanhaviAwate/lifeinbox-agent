
from datetime import date

from app.services.date_resolver import resolve_date_phrase


def test_relative_days():
    result = resolve_date_phrase(
        "in the next 7 days",
        reference_date=date(2026, 11, 26),
    )

    assert result["proposed_deadline"] == "2026-12-03"
    assert result["requires_confirmation"] is True


def test_relative_weeks():
    result = resolve_date_phrase(
        "in 2 weeks",
        reference_date=date(2026, 11, 26),
    )

    assert result["proposed_deadline"] == "2026-12-10"


def test_no_deadline():
    result = resolve_date_phrase(
        None,
        reference_date=date(2026, 11, 26),
    )

    assert result["proposed_deadline"] is None
    assert result["requires_confirmation"] is False
