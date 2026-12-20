import sys
from collections import deque

input = sys.stdin.readline

def main():
    n = int(input())
    grid = [list(map(int, input().split())) for _ in range(n)]

    heights = set()
    for row in grid:
        heights.update(row)

    ans = 1
    dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))

    for h in heights:
        visited = [[False] * n for _ in range(n)]
        count = 0

        for r in range(n):
            for c in range(n):
                if grid[r][c] > h and not visited[r][c]:
                    count += 1
                    visited[r][c] = True
                    q = deque([(r, c)])

                    while q:
                        cr, cc = q.popleft()
                        for dr, dc in dirs:
                            nr, nc = cr + dr, cc + dc
                            if 0 <= nr < n and 0 <= nc < n:
                                if not visited[nr][nc] and grid[nr][nc] > h:
                                    visited[nr][nc] = True
                                    q.append((nr, nc))

        ans = max(ans, count) 

    print(ans)

main()