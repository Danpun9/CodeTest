import sys

input = sys.stdin.readline

def main():
    abcd = [int(input()) for _ in range(4)]
    abcd.sort()

    ef = max(int(input()), int(input()))

    res = sum(abcd) - abcd[0] + ef

    print(f"{res}")

main()