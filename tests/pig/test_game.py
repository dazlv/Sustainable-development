import pytest

from pig.game import PigGame

"""Tests for pig.game."""

"""
According to general rules

Players take turns
Player can roll dice multiple times during their turn
Each roll that is not 1 gets added to turn total
A 1 loses turn total
A 1 ends the turn
When player holds then add score to turn total for that player
when player holds then set turn total back to 0
When player holds then end their turn
When players score reaches the goal then the player wins
Game does not continue after a player has won

Constructor

Raise ValueError if there are less than 2 players
Raise ValueError if there are duplicate player names
Raise ValueError if a goal is set to lower than 1
New game sets players score to 0
New game sets turn total to 0
New game does not have a winner
Set first player on list as starting player

Rolling

roll() returns dice value
Any roll other than 1 is added to turn total
Can roll mulyiple times in their turn
Rolling 1 does not add to players score
Rolling 1 gives turn to next player
Rolling after game has ended raises RuntTimeError

Holding

Holding adds turn total to current player's score
Holding with turn total of 0 does not change players score
Holding when player has won sets the player as winner
Holding when player has not won gives turn to next player
Holding after the game is over raises RunTimeError

Extra

Player has won if their score is equal to goal
Player has won if their score is larger than goal
Player can hold without rolling


"""


class FakeDie:
    """A stand-in for dice.Die whose rolls are given in advance."""

    def __init__(self, *values: int) -> None:
        self.values = list(values)

    def roll(self) -> int:
        return self.values.pop(0)


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


def test_the_first_player_starts(game):
    assert game.player == "Ada"


def test_the_scores_start_at_zero(game):
    assert all(score == 0 for score in game.scores.values())


def test_a_new_game_is_not_over(game):
    assert not game.is_over()


def test_the_goal_is_100_when_none_is_given(game):
    game = PigGame(["Ada", "Bo"])

    assert game.goal == 100


@pytest.mark.parametrize("value", [2, 3, 4, 5, 6])
def test_a_roll_from_2_to_6_adds_to_the_turn_total(game, value):
    game.die = FakeDie(value)

    game.roll()

    assert game.turn_total == value


@pytest.mark.parametrize(
    ("rolls", "turn_total"),
    [
        ([4], 4),
        ([5, 3], 8),
        ([6, 6, 6], 18),
        ([2, 2, 2, 2, 2, 2], 12),  # many small rolls
    ],
)
def test_rolls_add_up_to_the_turn_total(game, rolls, turn_total):
    game.die = FakeDie(*rolls)

    for _ in rolls:
        game.roll()

    assert game.turn_total == turn_total


def test_a_1_loses_the_turn_total_and_passes_the_turn(game):
    game.die = FakeDie(1)

    game.roll()

    assert game.turn_total == 0
    assert game.player == "Bo"


def test_a_hold_adds_the_turn_total_to_the_score(game):
    game.die = FakeDie(3)

    game.roll()
    game.hold()

    assert game.scores["Ada"] == 3


def test_a_hold_without_any_roll_passes_the_turn(game):
    game.hold()

    assert game.player == "Bo"


@pytest.mark.parametrize("count", [2, 3, 4])
def test_the_turn_goes_round_to_the_first_player_again(count):
    game = PigGame(["Ada", "Bo", "Larry", "Garry"][:count])

    for _ in range(count):
        game.hold()

    assert game.player == "Ada"


def test_pig_needs_at_least_two_players():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame(["Ada"])


def test_pig_needs_at_least_two_players_also_with_none():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame([])


def test_the_players_need_different_names():
    with pytest.raises(ValueError, match="the players need different names"):
        PigGame(["Ada", "Ada"])


def test_the_goal_must_be_at_least_1():
    with pytest.raises(ValueError, match="the goal must be at least 1"):
        PigGame(["Ada", "Bo"], goal=0)


def test_a_goal_of_1_is_allowed():
    game = PigGame(["Ada", "Bo"], goal=1)

    assert game.goal == 1


def test_no_roll_after_the_game_is_over(game):
    game.die = FakeDie(6, 6, 6, 6)

    for _ in range(4):
        game.roll()
    game.hold()

    with pytest.raises(RuntimeError, match="the game is over"):
        game.roll()


def test_no_hold_after_the_game_is_over(game):
    game.die = FakeDie(6, 6, 6, 6)

    for _ in range(4):
        game.roll()
    game.hold()

    with pytest.raises(RuntimeError, match="the game is over"):
        game.hold()


def test_a_score_exactly_at_the_goal_wins(game):
    game.die = FakeDie(6, 6, 4, 4)
    for _ in range(4):
        game.roll()

    game.hold()

    assert game.winner == "Ada"
