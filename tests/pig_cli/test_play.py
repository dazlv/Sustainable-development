"""Tests for pig_cli.play."""

import pytest

from pig_cli.play import computer_turn, computer_wants_to_roll, human_turn, is_hold, play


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


def answers(*replies):
    """A stand-in for input that gives the replies, in order, whatever it is asked."""
    queue = list(replies)
    return lambda prompt: queue.pop(0)


def dice(*values):
    """A stand-in for a die values in order"""
    queue = list(values)
    return lambda: queue.pop(0)


def test_your_rolls_add_up_and_a_hold_adds_them_to_your_score():
    said = []

    score = human_turn(10, roll=dice(4, 5), ask=answers("r", "r", "h"), say=said.append)

    assert score == 19
    assert said == ["You rolled a 4.", "You rolled a 5.", "You hold. Your score is 19."]


def test_holding_without_rolling_leaves_score_unchanged():
    said = []

    score = human_turn(10, roll=dice(), ask=answers("h"), say=said.append)

    assert score == 10
    assert said == ["You hold. Your score is 10."]


def test_rolling_a_one_does_not_add_turn_total_to_score():
    said = []

    score = human_turn(10, roll=dice(5, 1), ask=answers("r", "r"), say=said.append)

    assert score == 10
    assert said == ["You rolled a 5.", "You rolled a 1 and lose your turn total."]


def test_computer_rolls_add_up_and_a_hold_adds_them_to_its_score():
    said = []

    score = computer_turn(0, roll=dice(6, 6, 6, 6), pause=0, say=said.append)

    assert score == 24
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer holds. Its score is 24.",
    ]


def test_computer_rolling_a_one_does_not_add_turn_total_to_score():
    said = []

    score = computer_turn(10, roll=dice(5, 1), pause=0, say=said.append)

    assert score == 10
    assert said == ["The computer rolled a 5.", "The computer rolled a 1 and loses its turn total."]


def test_computer_stops_at_its_hold_limit():
    said = []

    score = computer_turn(0, roll=dice(6, 6, 6, 2), pause=0, say=said.append)

    assert score == 20
    assert said[-1] == "The computer holds. Its score is 20."


def test_computer_stops_at_its_goal():
    said = []

    score = computer_turn(95, roll=dice(5), pause=0, say=said.append)

    assert score == 100
    assert said == ["The computer rolled a 5.", "The computer holds. Its score is 100."]


@pytest.mark.parametrize(
    ("rolls", "replies", "expected_winner"),
    [([6] * 17, ["r"] * 17 + ["h"], "you"), ([6] * 17, ["h"] * 5, "computer")],
)
def test_returns_a_winner(rolls, replies, expected_winner):
    said = []

    output = play(roll=dice(*rolls), pause=0, ask=answers(*replies), say=said.append)

    assert output == expected_winner
