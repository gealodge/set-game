# Overview
This is a repo to model playing the game SET, a pattern-matching card game.

This repo first models the game itself in Python, with the vision of extending it, to be able to play live.

## What is Set?

### The cards
Set has x cards of shapes in various patterns, with the following categories:
- number
  - 1
  - 2
  - 3
- colour
  - red
  - green
  - purple
- shape
  - diamond
  - oval
  - squiggle
- fill
 - solid
 - striped
 - open

3 choices across 4 categories makes 3^4 possible cards, 81.

### What makes a set?

A set is a combination of 3 cards, which, for each category, match or are unique.
As there is only 1 of each card, there will always be at least one category for which the cards are unique.

For example:
_same number, same colour, same shape but different fill:_
3 cards each with 3 green squiggles, different fill
- 3 solid green squiggles
- 3 striped green squiggles
- 3 empty green squiggles

_unique everything:_
- 3 solid green squiggles
- 2 striped red diamonds
- 1 empty purple oval

### How to play the game
12 cards are dealt on the table at first.

If you spot a set, you shout "Set!".
If the set is valid, you claim the set.
Another 3 cards are dealt.

This repeats until either no set can be found.
If there are additional cards left in the deck,
you can deal an additional 3 cards, taking the total to 15.

The winner is the player who has the most sets at the end of the game.

## This repo
This repo runs with `uv`. Run scripts with e.g. `uv run main.py`.

The cards for playing the game are set up in `cards.py`
Player strategies are in `players.py`
Game state is in `main.py`

Do linting with `ruff check .` and type checking with `ty check`.