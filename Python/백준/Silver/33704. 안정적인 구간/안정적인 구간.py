import sys

input = sys.stdin.readline

def main():
    n = int(input())
    a = list(map(int, input().split()))

    if n == 2 and a[0] > a[1]:
        print("NO")
    else:
        print("YES")


if __name__ == "__main__":
    main()