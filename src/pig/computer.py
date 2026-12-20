"""Computer players for Pig."""

from pig.game import PigGame


class HoldAt:
    """Computer player that holds when turn total reaches limit."""

    def __init__(self, limit: int = 20) -> None:
        """Strategy for computer using turn total limit."""
        self.limit = limit

    def wants_to_roll(self, game: PigGame) -> bool:
        """Determine whether computer should roll or not."""
        reached_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal

        return not (reached_limit or holding_wins)


def play_turn(game: PigGame, strategy: HoldAt) -> list[int]:
    """Play turn depending on strategy and returns rolled dice values"""
    player = game.player
    rolled_values = []
    while game.player == player and strategy.wants_to_roll(game):
        roll_value = game.roll()
        rolled_values.append(roll_value)

    if game.player == player:
        game.hold()

    return rolled_values
