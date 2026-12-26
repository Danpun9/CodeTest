import sys

input = sys.stdin.readline


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def union(parent, rank, a, b):
    a = find(parent, a)
    b = find(parent, b)
    if a == b:
        return False
    if rank[a] < rank[b]:
        a, b = b, a
    parent[b] = a
    if rank[a] == rank[b]:
        rank[a] += 1
    return True


def main():
    N = int(input())
    edges = []

    for i in range(1, N + 1):
        w = int(input())
        edges.append((w, 0, i))

    for i in range(1, N + 1):
        row = list(map(int, input().split()))
        for j in range(i + 1, N + 1):
            edges.append((row[j - 1], i, j))

    edges.sort(key=lambda x: x[0])

    parent = list(range(N + 1))
    rank = [0] * (N + 1)

    answer = 0
    used = 0
    for cost, u, v in edges:
        if union(parent, rank, u, v):
            answer += cost
            used += 1
            if used == N:
                break

    print(answer)


if __name__ == "__main__":
    main()