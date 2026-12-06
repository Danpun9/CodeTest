import sys

input = sys.stdin.readline


def main():
    n, m = map(int, input().split())
    k = int(input())
    arr = [list(map(int, input().split())) for _ in range(n)]

    if k == 0:
        print(sum(sum(row) for row in arr))
        return

    left = [[0] * m for _ in range(n)]
    right = [[0] * m for _ in range(n)]
    up = [[0] * m for _ in range(n)]
    down = [[0] * m for _ in range(n)]

    for r in range(n):
        for c in range(m):
            if arr[r][c] == 1:
                left[r][c] = (left[r][c - 1] if c > 0 else 0) + 1
        for c in range(m - 1, -1, -1):
            if arr[r][c] == 1:
                right[r][c] = (right[r][c + 1] if c < m - 1 else 0) + 1

    for c in range(m):
        for r in range(n):
            if arr[r][c] == 1:
                up[r][c] = (up[r - 1][c] if r > 0 else 0) + 1
        for r in range(n - 1, -1, -1):
            if arr[r][c] == 1:
                down[r][c] = (down[r + 1][c] if r < n - 1 else 0) + 1

    cnt = 0

    for r in range(k, n - k):
        for c in range(k, m - k):
            if (
                arr[r][c] == 1
                and left[r][c] >= k + 1
                and right[r][c] >= k + 1
                and up[r][c] >= k + 1
                and down[r][c] >= k + 1
            ):
                cnt += 1

    print(cnt)


if __name__ == "__main__":
    main()
