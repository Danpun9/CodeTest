import sys

input = sys.stdin.readline


def main():
    n = int(input())
    boxes = list(map(int, input().split()))

    boxes.sort()

    answer = 0
    box_sum = 0


    for box in boxes:
        if box >= box_sum:
            box_sum += box
            answer += 1

    print(answer)

if __name__ == "__main__":
    main()