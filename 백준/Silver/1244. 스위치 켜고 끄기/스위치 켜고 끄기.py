import sys

input = sys.stdin.readline

def main():
    n = int(input())
    switch = [x == '1' for x in input().strip().split()]
    switch = [False] + switch

    k = int(input())
    for _ in range(k):
        a,b = map(int, input().strip().split())

        if a == 1:
            mul = b
            while mul <= n:
                switch[mul] = not switch[mul]
                mul += b
                
            
        else:
            switch[b] = not switch[b]

            l = b - 1
            r = b + 1

            while True:
                if l <= 0 or r > n:
                    break
                
                if switch[l] != switch[r]:
                    break

                switch[l] = not switch[l]
                switch[r] = not switch[r]

                l -= 1
                r += 1
            
    for i in range(1, n+1):
        print(f"{1 if switch[i] else 0}", end=" ")
        if i % 20 == 0:
            print()

main()