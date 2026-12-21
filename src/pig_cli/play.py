"""Pig in the terminal, you against the computer.

Written the quick way: it works, it has no tests, and it is hard to test.
"""

import random
import time

GOAL = 100
COMPUTER_HOLDS_AT = 20


def roll_die() -> int:
    """Roll a die with 6 sides and return result"""
    return random.randint(1, 6)


def human_turn(score: int, roll=roll_die, ask=input, say=print) -> int:
    """Play human's turn and return its score"""
    turn_total = 0
    while True:
        answer = ask(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            score += turn_total
            say(f"You hold. Your score is {score}.")
            return score
        value = roll()
        if value == 1:
            say("You rolled a 1 and lose your turn total.")
            return score
        turn_total += value
        say(f"You rolled a {value}.")


def computer_turn(score: int, roll=roll_die, pause: float = 0.5, say=print) -> int:
    """Play computer's turn and return its score"""
    turn_total = 0
    while computer_wants_to_roll(score, turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()
        if value == 1:
            say("The computer rolled a 1 and loses its turn total.")
            return score
        turn_total += value
        say(f"The computer rolled a {value}.")
    score += turn_total
    say(f"The computer holds. Its score is {score}.")
    return score


def play(roll=roll_die, pause: float = 0.5, ask=input, say=print) -> str:
    """Play the game and return winner"""
    player_score = 0
    computer_score = 0

    say(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")
    while True:
        player_score = human_turn(player_score, roll, ask, say)
        if player_score >= GOAL:
            say("You win!")
            return "you"
        computer_score = computer_turn(computer_score, roll, pause, say)
        if computer_score >= GOAL:
            say("The computer wins.")
            return "computer"
        say(f"You have {player_score}, the computer {computer_score}.")


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case. Any other answer rolls."""
    return answer.strip().lower() == "h"


def computer_wants_to_roll(score: int, turn_total: int) -> bool:
    """Return whether computer wants to roll"""
    under_hold_limit = turn_total < COMPUTER_HOLDS_AT
    not_won_yet = score + turn_total < GOAL

    return under_hold_limit and not_won_yet


def main() -> None:
    while True:
        play()
        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return
