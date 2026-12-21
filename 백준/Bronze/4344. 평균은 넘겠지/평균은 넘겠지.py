import sys

input = sys.stdin.readline


def main():
    c = int(input().strip())

    for _ in range(c):
        score = list(map(int, input().strip().split()))
        n = score.pop(0)
        avg = sum(score) / n

        cnt = 0
        for i in score:
            if i > avg:
                cnt += 1

        print(f"{(cnt/n * 100):.3f}%")


if __name__ == "__main__":
    main()
