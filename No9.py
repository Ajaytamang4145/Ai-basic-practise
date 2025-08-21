#WAP to solve any one Cryptarithmetic Problem (like TWO +TWO = FOUR or  SEND +MORE = MONEY ). 
from itertools import permutations

def solve():
    letters = 'TWOFUR'
    digits = range(10)

    for perm in permutations(digits, len(letters)):
        t, w, o, f, u, r = perm

        if t == 0 or f == 0:
            continue

        two = t * 100 + w * 10 + o
        four = f * 1000 + o * 100 + u * 10 + r

        if two + two == four:
            print(f"TWO = {two}")
            print(f"FOUR = {four}")
            print(f"{two} + {two} = {four}")
            break

solve()
