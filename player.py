"""
Player class with various strategies available.

Pair and Seek: for each pair of cards, find the complementary card of the set
and see if it's on the table

Triple and Validate: for each trio of cards, validate whether it is a legitimate set or not

Clustering [TODO]: cluster cards by each feature and see what set candidates might remain.
Tries to emulate human strategy, but is more convoluted than the above two.
"""

import itertools

from cards import Card
from utils import strategy_timer

class Player():
    def __init__(self):
        self.sets = []
        self.found_set = False

    def declare_set(self, found_set: set):
        self.found_set = True
        print(f"Set! {found_set}")

    @strategy_timer
    def pair_and_seek(self, field: list[Card]):
        "For each pair of cards, identify which card would complement the set and seek it"
        card_pairs = itertools.combinations(field, 2)
        for first, second in card_pairs:
            # colour
            if first.colour == second.colour:
                target_colour = first.colour
            else:
                colours = {"green", "red", "purple"}
                target_colour = (colours - {first.colour, second.colour}).pop()
            
            # number
            if first.number == second.number:
                target_number = first.number
            else:
                numbers = {1,2,3}
                target_number = (numbers - {first.number, second.number}).pop()
            
            # shape
            if first.shape == second.shape:
                target_shape = first.shape
            else:
                shapes = {"diamond", "oval", "squiggle"}
                target_shape = (shapes - {first.shape, second.shape}).pop()
            
            # fill
            if first.fill == second.fill:
                target_fill = first.fill
            else:
                fills = {"solid", "striped", "empty"}
                target_fill = (fills - {first.fill, second.fill}).pop()

            target_card = Card(number=target_number, colour=target_colour, fill=target_fill, shape=target_shape)

            print(f"{first} and {second} need:\n{target_card}\n")
            
            if target_card in field:
                self.found_set = True
                field_set = {first, second, target_card}
                self.declare_set(field_set)
                return field_set
        
        if self.found_set == False:
            print("No set found! More cards, perhaps?")
            return None

    @strategy_timer
    def triple_and_validate(self, field: list[Card]):
        "For each combination of three cards, validate whether they comprise a valid set"
        card_trios = itertools.combinations(field, 3)
        print(f"card_trios has type {type(card_trios)}")
        
        for first, second, third in card_trios:
            numbers = set([first.number, second.number, third.number])
            fills = set([first.fill, second.fill, third.fill])
            colours = set([first.colour, second.colour, third.colour])
            shapes = set([first.shape, second.shape, third.shape])
            features = [numbers, fills, colours, shapes]
            print(f"features:\n{features}")
            for feature in features:
                # feature combos are valid if there is one or three total
                invalid_set = False
                if len(feature) == 2:
                    invalid_set = True
                    break
                if invalid_set == True:
                    break

                # if there are no breaks, every feature combo is valid
                self.found_set = True
                field_set = {first, second, third}
                self.declare_set(field_set)
                return field_set
            
            # if no set is found in the triples, return no set found
            print("No set found. More cards perhaps?")
            return None
                    
    # splitter strat is human-like behaviour, but not fully implemented yet
    def execute_splitter(self, field: list[Card]):
        "Try finding sets by continuously finding matching subsets"
        for card in field:
            # check for variable matches then mismatches
            greens, reds, purples = self.colour_splitter()
        pass
    
    def colour_splitter(self, cards: list[Card]):
        greens = [card for card in cards if card.colour == "green"]
        reds = [card for card in cards if card.colour == "red"]
        purples = [card for card in cards if card.colour == "purple"]

        return greens, reds, purples
    
    def number_splitter(self, cards: list[Card]):
        ones = [card for card in cards if card.number == 1]
        twos = [card for card in cards if card.number == 2]
        threes = [card for card in cards if card.number == 3]

        return ones, twos, threes
    
    def shape_splitter(self, cards: list[Card]):
        diamonds = [card for card in cards if card.shape == "diamond"]
        ovals = [card for card in cards if card.shape == "oval"]
        squiggles = [card for card in cards if card.shape == "squiggle"]

        return diamonds, ovals, squiggles
    
    def fill_splitter(self, cards: list[Card]):
        solids = [card for card in cards if card.fill == "solid"]
        stripes = [card for card in cards if card.fill == "striped"]
        empties = [card for card in cards if card.fill == "empty"]

        return solids, stripes, empties