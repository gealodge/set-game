"""
Set up the cards.

4 features, each with 3 values. Cards class to hold the deck, shuffle cards and deal them to the table
"""
import itertools
import random
from dataclasses import dataclass
from enum import Enum

NUMBER = [1, 2, 3]
FILL = ["solid", "striped", "open"]
COLOUR = ["green", "red", "purple"]
SHAPE = ["diamond", "oval", "squiggle"]

# FEATURE_SET = {NUMBER, FILL, COLOUR, SHAPE}

# Enum structure for later
class Number(Enum):
    ONE = 1
    TWO = 2
    THREE = 3

class Fill(Enum):
    SOLID = "solid"
    STRIPED = "striped"
    OPEN = "open"

class Colour(Enum):
    GREEN = "green"
    RED = "red"
    PURPLE = "purple"

class Shape(Enum):
    DIAMOND = "diamond"
    OVAL = "oval"
    SQUIGGLE = "squiggle"

@dataclass(frozen=True)
class Card:
    "Set card"
    number: int
    fill: str
    colour: str
    shape: str
    
    def __repr__(self):
        return f"{self.number} {self.fill} {self.colour} {self.shape}"


def generate_cards() -> list[Card]:
     card_variables = [NUMBER, FILL, COLOUR, SHAPE]
     all_combinations = list(itertools.product(*card_variables))
     return [Card(*combination) for combination in all_combinations]

class Cards():

    def __init__(self):
        self.deck = generate_cards()
        self.field = []

    def shuffle_deck(self) -> None:
        random.shuffle(self.deck)
    
    def deal(self, num: int = 12) -> None:
        target = min(num, len(self.deck))
        while len(self.field) < target:
            dealt_card = self.deck.pop()
            self.field.append(dealt_card)
        
        print(f"There are {num} cards on the table. There are {len(self.deck)} cards remaining")
        print(f"The cards are:\n{self.field}")


if __name__ == "__main__":
    cards = Cards()
    cards.shuffle_deck()
    cards.deal()

    print(cards.field)