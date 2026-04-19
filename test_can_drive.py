import pytest
from can_drive_function import can_drive


def test_can_drive_when_all_conditions_are_met():
    result = can_drive(20, True, True)
    assert result is True


def test_cannot_drive_if_under_18():
    result = can_drive(17, True, True)
    assert result is False


def test_cannot_drive_without_license():
    result = can_drive(25, False, True)
    assert result is False


def test_cannot_drive_without_insurance():
    result = can_drive(30, True, False)
    assert result is False


def test_exactly_18_years_old_is_allowed():
    result = can_drive(18, True, True)
    assert result is True
