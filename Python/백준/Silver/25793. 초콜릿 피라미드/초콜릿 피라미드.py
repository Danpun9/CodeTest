import sys

input = sys.stdin.readline

t = int(input())
out = []
for _ in range(t):
    r, c = map(int, input().split())
    if r > c:
        r, c = c, r
    d = c - r
    white = r * (2 * r * r + 3 * r * d + 1) // 3
    dark = white - r
    out.append(f"{white} {dark}")

print("\n".join(out) + "\n")