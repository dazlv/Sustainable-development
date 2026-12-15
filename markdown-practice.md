# Markdown practice

# The dice example

## What it does

File [`dice.py`](src/dice/dice.py) contains two classes `Die` and `Hand`. When combined they create a die with 6 sides by default and then throw it 5 times. The result is then returned as an integer of all die throws combined. File [`__main__.py`](src/dice/__main__.py) imports Hand class, calls its `roll()` function and prints the results.

- `Die` responsible for creating a die and rolling it
- `Hand` responsible for storing 5 dice in a list, then roll them in new list and return sum of all die. 
## The code

```python
def __init__(self, count: int = 5, rng: random.Random | None = None) -> None:
    rng = rng or random.Random()
    self.dice = [Die(rng=rng) for _ in range(count)]
```

I found the constructor of `Hand` interesting, because it saves 5 dice with random parameter in a list. I would have normally rolled all die before adding them to a list.

## Measurements

| Method          | Cyclomatic complexity | Cognitive complexity |
|-----------------|----------------------:|------------:|
| `Die.__init__`  | 3 | 2 |
| `Hand.__init__` | 3 | 1 |
| `Hand.total` | 3 | 1 |
| `Hand.roll` | 2 | 0 |
| `Die.roll` | 1 | 0 |

Git bash command: uv run poe metrics\
Cyclomatic complexity measures points in code where it can branch. Looking at the table, we have low branching, because the numbers are very low.
Cognitive complexity measures how readable and maintainable the code is for a human. Based on the numbers, the current code is easy to read and maintain.
## Test coverage

![Coverage report for the dice package: every line is run by a test](img/coverage.png)

*Figure 1. The coverage report for `dice.py`. Every line is green: the tests run all of it, the error for a die with too few sides too.*

## Diagrams

```mermaid
classDiagram
    class Random {
        +randint(a, b) int
    }

    class Hand {
        +list~Die~ dice
        +__init__(count, rng)
        +roll() list~int~
        +total() int
    }

    class Die {
        +int sides
        -Random _rng
        +int value
        +__init__(sides, rng)
        +roll() int
    }

    Hand "1" *-- "*" Die : contains
    Hand ..> Random : injects
    Die ..> Random : uses
```

```mermaid
flowchart TD
    A[Start] --> B[uv run python -m dice]
    B --> C["call main()"]
    C --> D[create Hand]
    D --> E["call hand.roll()"]
    E --> F[roll all dice]
    F --> G[generate random value for each die]
    G --> H[store die values and return list]
    H --> I["call hand.total()"]
    I --> J[calculate sum of die values]
    J --> K[print individual die values and sum]
    K --> L[End]
```
