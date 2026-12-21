"""Tests for pig_cli.play."""

import pytest

from pig_cli.play import computer_wants_to_roll, is_hold


def test_the_computer_holds_below_its_limit_when_holding_wins():
    assert not computer_wants_to_roll(95, 5)


@pytest.mark.parametrize(
    ("answer", "expected"),
    [
        ("h", True),
        ("H", True),
        ("hold", False),
        ("r", False),
        ("R", False),
        ("", False),
        ("2", False),
    ],
)
def test_is_hold(answer, expected):
    assert is_hold(answer) == expected


@pytest.mark.parametrize(
    ("score", "turn_total", "expected"),
    [
        (0, 0, True),
        (0, 19, True),
        (0, 20, False),
        (0, 24, False),
        (95, 4, True),
        (95, 5, False),
        (99, 6, False),
    ],
)
def test_computer_wants_to_roll(score, turn_total, expected):
    assert computer_wants_to_roll(score, turn_total) == expected
