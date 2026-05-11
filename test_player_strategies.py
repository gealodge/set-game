from player import Player
from cards import Card

card_one = Card(
    number=1,
    fill="solid",
    colour="green",
    shape="oval"
    )
card_two = Card(
    number=2,
    fill="solid",
    colour="green",
    shape="oval"
    )
card_three = Card(
    number=3,
    fill="solid",
    colour="green",
    shape="oval"
    )

table = [card_one, card_two, card_three]
print(f"table is:\n{table}")

player = Player()

# triple_and_validate
print("Testing strategy: Triple and Validate")
result = player.triple_and_validate(table)
print(f"result: {result or 'no set found'}")

# pair_and_seek
print("Testing strategy: Pair and Seek")
result = player.pair_and_seek(table)
print(f"result: {result or 'no set found'}")
