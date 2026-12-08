import sys

input = sys.stdin.readline

N = int(input().strip())
arr = list(map(int, input().split()))

parity = 0
has_even = False

for i, x in enumerate(arr):
    parity = (parity + (x % 2)) % 2
    if i < N - 1 and parity == 0:
        has_even = True

if parity == 1 or (parity == 0 and has_even):
    print(1)
else:
    print(0)