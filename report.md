# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Davis Valaskevics*
- **Email:** *davis.valaskevics0016@stud.hkr.se*
- **Education program:** *your program*
- **Group in Assignment 2:** *the group, and a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->

I currently think that clean code is code that is easy to maintain, is easy to read for any person with programming knowledge, and easily testable.

What makes code easy to read, test and change is smaller code blocks in a single method aswell as that it is resposible only for single thing and does not have external dependencies from other libraries or modules.

One example from current exercises that represents clean code, in my opinion is the code below, because even though it uses random number generator, you can still provide your own number for it instead, as it is supplied as one of the parameters.

```python
    def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
        if sides < 2:
            raise ValueError(f"a die needs at least 2 sides, got {sides}")
        self.sides = sides
        self._rng = rng or random.Random()
        self.value: int | None = None
```
## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

The python project is set up in this course by cloning teachers repository and following the exercise structure. There are tools included that help us students to run code faster and also provide us with tests and additional data, like coverage. 

I have not used most of the provided tools before the start of this project. Tools like uv, poe, ruff, complexipy are all new to me. 

I would definitely use complexipy in future as it provides measurements for code readability, testability and maintainability. While those measurements are not all powerful, they can still provide guidelines and insights that could make building of a project more efficient.

### What I did

I went through exercises 1-3 and followed all the instructions, which helped me to get started with the Assignment 3 and markdown.


### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did

I practiced how to analyse the code to see which tests are needed aswell as how to write them. Some parts taht I found interesting were ways to write tests, for example instead of writing a new test function for each separate value, we can do all of them in one test. Below are some that I found interesting:

```python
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
```

Later I did coverage while following the instructions and while it showed that `game.py` had 100% coverage, I still had failing test, which was due to game not accounting for score being the same as the goal. It was fixed by checking if score is larger or equal to goal instead of only larger.

### An open question

This exercise makes me think. Why does coverage show 100% if there are still things to test?
### What I think now

I think coverage metrics are more important when they show that the percentage is less than 100 than if it were 100, because if it is not full coverage then it makes me go back and re-read which tests could be missing, but when it shows 100% then it feels like all tests are done and everything is accounted for.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

In this exercise I did Test Driven Development where I had to write tests for code that did not exist. I first wrote a test, for example:

```python
def test_play_turn_returns_list_of_rolled_values(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    rolled_list = play_turn(game, HoldAt(20))

    assert rolled_list == [6, 6, 6, 4]
```

I then checked if the test would pass, if it did not, then I added xFail mark:

```python
@pytest.mark.xfail(strict=True, reason="Some reason")
```

Adding a mark made the test pass as xfail even though I still did not have the actual implementation. Then I commited this code as Red so that I could check what needs to be done when I come back to coding.

Once that was done then I added the implementation that would make the test pass:

```python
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
```

Ofcourse can't forget to refactor the code if neccessary. This time there was minimal refactoring, mostly Type hints, docstrigns and minimal code changes.

To summarise, actually even though this exercise was very time consuming, I enjoyed it and it was easier to build code after making the tests first.

### An open question
I am not entirely sure about this one. If I test a different functionality for the same test method and it passes without a fail, should I force a fail and commit or only commit green marker? Would it bring any value?
### What I think now

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

In this exercise I wrote characterization tests where I wrote how the game works and not how it should work. This was important to remember, because often when I write code then I test the code in a way I know it should work and not how the current implementation works. Doing this I was able to find some bugs, mostly for inputs, where it was asked to roll or hold.

Then I further worked on seams, which were the most difficult and time consuming so far. It was difficult to keep track where I changed parameters, because I started doing both computer and human roll function editing at the same time. I also had to find out where some parameters were missing in order to pass the right values.

Here is an example of seam that I did:

```python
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
```

Human and Computer had different parameters, aswell as play method itself.

After being done with the seams, I ran tests to see that old tests were working and also wrote new tests to see that seams and new return values were working properly.

```python
@pytest.mark.parametrize(
    ("rolls", "replies", "expected_winner"),
    [([6] * 17, ["r"] * 17 + ["h"], "you"), ([6] * 17, ["h"] * 5, "computer")],
)
def test_returns_a_winner(rolls, replies, expected_winner):
    said = []

    output = play(roll=dice(*rolls), pause=0, ask=answers(*replies), say=said.append)

    assert output == expected_winner
```


### An open question
I wonder if it is neccessary to have 100% coverage? I received 89% coverage score, because main method was not tested.
### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
