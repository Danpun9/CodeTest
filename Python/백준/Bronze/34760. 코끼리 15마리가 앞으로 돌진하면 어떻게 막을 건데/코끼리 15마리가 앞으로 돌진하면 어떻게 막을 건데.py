import sys

input = sys.stdin.readline

elephant = list(map(int, input().split()))

last_elephant = elephant[-1]
max_elephant = max(elephant)

flag = False
for i in range(len(elephant)):
    if flag and elephant[i] == max_elephant:
        flag = False
        break

    if elephant[i] == max_elephant:
        flag = True

if last_elephant != max_elephant or not flag:
    print(f"{max_elephant + 1}")
else:
    print(f"{last_elephant}")