import sys

input = sys.stdin.readline


def main():
    n, m = map(int, input().split())
    graph = [[False] * (n + 1) for _ in range(n + 1)]

    for _ in range(m):
        a, b = map(int, input().split())
        graph[a][b] = True

    for k in range(1, n + 1):
        row_k = graph[k]
        for i in range(1, n + 1):
            row_i = graph[i]
            if row_i[k]:
                for j in range(1, n + 1):
                    if row_k[j]:
                        row_i[j] = True
    res = 0
    for i in range(1, n + 1):
        known = 0
        for j in range(1, n + 1):
            if i == j:
                continue
            if graph[i][j] or graph[j][i]:
                known += 1

        if known == n - 1:
            res += 1

    print(res)


if __name__ == "__main__":
    main()
