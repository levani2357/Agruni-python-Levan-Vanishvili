import random

x = random.randint(1, 4)
if x == 1:
    y = "clubs"
elif x == 2:
    y = "diamonds"
elif x == 3:
    y = "hearts"
elif x == 4:
    y = "spades"

z = random.randint(2, 14)
if z == 11:
    z = "J"
elif z == 12:
    z = "Q"
elif z == 13:
    z = "K"
elif z == 14:
    z = "A"

print(z, y)