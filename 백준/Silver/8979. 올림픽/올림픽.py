import sys

input = sys.stdin.readline

class Country:
    def __init__(self, num, gold, silver, bronze):
        self.num = num
        self.gold = gold
        self.silver = silver
        self.bronze = bronze



def main():
    n, k = map(int, input().split())
    countries = []
    target = None

    for _ in range(n):
        num, gold, silver, bronze = map(int, input().split())
        c = Country(num, gold, silver, bronze)
        countries.append(c)
        if num == k:
            target = c

    target_medal = (target.gold, target.silver, target.bronze)
    rank = 1

    for c in countries:
        if (c.gold, c.silver, c.bronze) > target_medal:
            rank += 1

    print(rank)



if __name__ == "__main__":
    main()