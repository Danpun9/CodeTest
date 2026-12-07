import sys

input = sys.stdin.readline

def main():
    k = int(input())

    if k == 2 or k == 4 or k == 6 or k == 8:
        print(0)    
    else:
        print(8)

if __name__ == "__main__":
    main()