import sys

input = sys.stdin.readline

def main():
    n = int(input())

    for _ in range(n):
        x = int(input())

        if x % 2 == 0:
            print(f"{x} is even")
        else:
            print(f"{x} is odd")

main()