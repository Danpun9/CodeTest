import sys

input = sys.stdin.readline

def main():
        
    n = int(input())

    card = dict()

    for _ in range(n):
        name, score = input().split()
        score = int(score)

        card[name] = card.get(name, 0) + score

    for name, score in card.items():
        if score == 5:
            print("YES")
            return

    print("NO")

if __name__ == "__main__":
    main()