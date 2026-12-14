import sys

input = sys.stdin.readline


def main():
    n = int(input().strip())
    s = input().strip()

    p = s.index("P")
    a = s.index("A")
    u = s.index("U")
    l = s.index("L")

    if not (p < a < u < l):
        print("NO")
        return

    gaps = [p, a - p - 1, u - a - 1, l - u - 1, n - 1 - l]

    if all(gap % 2 == 0 for gap in gaps):
        print("YES")
    else:
        print("NO")


main()
