import sys

input = sys.stdin.readline


def main():
    t = int(input())
    for _ in range(t):
        input()
        arr = input().strip().split(" + ")

        res = 0
        for i in arr:
            if i == "!":
                res = 10
                break

            res += int(i)

        if res > 9:
            print("!")
        else:
            print(res)


main()

