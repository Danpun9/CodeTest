import sys

input = sys.stdin.readline

s = input().strip()
stack = []
answer = 0

for i, ch in enumerate(s):
    if ch == '(':
        stack.append(ch)
    else:
        stack.pop()
        if s[i - 1] == '(':
            answer += len(stack)
        else:
            answer += 1

print(answer)