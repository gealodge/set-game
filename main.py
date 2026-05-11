from cards import Cards
from player import Player

def main():
    # Establish players and the board
    player_one = Player()
    cards = Cards()
    cards.shuffle_deck()
    
    # Deal the first 12 cards
    cards.deal(12)

    # result = player_one.pair_and_seek(cards.field)
    result = player_one.triple_and_validate(cards.field)
    
    if result:
        for card in result:
            cards.field.remove(card)
    else:
        cards.deal(num=15)

    
    result = player_one.pair_and_seek(cards.field)
    # result = player_one.triple_and_validate(cards.field)

    if result:
        for card in result:
            cards.field.remove(card)
    else:
        print("Well, that's rather unlikely!")



if __name__ == "__main__":
    main()
