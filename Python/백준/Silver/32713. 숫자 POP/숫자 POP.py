import sys

input = sys.stdin.readline


def main():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    indices = {}
    for idx, val in enumerate(a):
        indices[val] = indices.get(val, []) + [idx]

    max_len = -1

    for pos in indices.values():
        l = 0
        for r in range(len(pos)):
            while (pos[r] - pos[l] + 1) - (r - l + 1) > k:
                l += 1
            max_len = max(max_len, r - l + 1)

    print(max_len)


main()
