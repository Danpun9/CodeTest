import sys
from collections import deque

input = sys.stdin.readline


def main():
    first_line = input().split()
    if not first_line:
        return
    N, M = map(int, first_line)

    coins = list(map(int, input().split())) if N > 0 else []

    if M == 0:
        print(0)
        return

    OFFSET = 2000
    dist = [-1] * 4001
    dist[OFFSET] = 0
    q = deque([0])

    while q:
        curr = q.popleft()
        for p in coins:
            nxt = curr + p
            if -2000 <= nxt <= 2000 and dist[nxt + OFFSET] == -1:
                dist[nxt + OFFSET] = dist[curr + OFFSET] + 1
                if nxt == M:
                    print(dist[nxt + OFFSET])
                    return
                q.append(nxt)

    print(-1)


main()
