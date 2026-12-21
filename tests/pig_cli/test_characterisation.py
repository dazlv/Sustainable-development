"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_the_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "h"], [4, 5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You hold. Your score is 9.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 9, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_rolling_one_loses_turn_total(run):
    output = run(["r", "r"], [6, 1, 3, 1])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 6. Roll or hold? [r/h] You rolled a 1 and lose your turn total.\n"
        "The computer rolled a 3.\n"
        "The computer rolled a 1 and loses its turn total.\n"
        "You have 0, the computer 0.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize(
    ("inputs", "expected"),
    [
        ("r", "You rolled a 6."),
        ("2", "You rolled a 6."),
        ("", "You rolled a 6."),
        ("H", "You hold. Your score is 0."),
        ("h", "You hold. Your score is 0."),
    ],
)
def test_different_inputs_for_rolling_answers(run, inputs, expected):
    output = run([inputs], [6, 1])
    assert expected in output
