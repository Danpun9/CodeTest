import sys

input = sys.stdin.readline

b,n,m = map(int, input().strip().split())

items = {}

for _ in range(n):
    name, price = input().strip().split()
    items[name] = int(price)

flag = True

for _ in range(m):
    name = input().strip()

    if b >= items[name]:
        b -= items[name]
    else:
        flag = False
        break

if flag:
    print("acceptable")
else:
    print("unacceptable")