import sys

data = sys.stdin.read().split()

n = int(data[0])
c1 = data[1:].count('1')
c2 = n - c1

if c1 >= c2 and (c1 - c2) % 3 == 0:
    print("Yes")
else:
    print("No")