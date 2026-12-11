import sys

input = sys.stdin.readline

def main():
    n = int(input())

    for i in range(10):
        for j in range(10):
            if i * j == n:
                print(1)
                return

    print(0)

main()