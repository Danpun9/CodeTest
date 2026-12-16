import sys

input = sys.stdin.readline

def main():
    a = input().strip()
    b = input().strip()

    moum = set()

    moum.add("a")
    moum.add("e")
    moum.add("i")
    moum.add("o")
    moum.add("u")

    sub1 = ""

    flag1 = False
    flag2 = False
    for i in a:
        if i in moum:
            flag1= True
            sub1 += f"{i}"
            continue
            
        if flag1:
            flag2 = True
            break

        sub1 += f"{i}"

    if not flag1 or not flag2:
        print("no such exercise")
        return
    
    sub2 = ""

    flag1 = False
    flag2 = False
    for i in b:
        if i in moum:
            flag1= True
            sub2 += f"{i}"
            continue
            
        if flag1:
            flag2 = True
            break

        sub2 += f"{i}"

    if not flag1 or not flag2:
        print("no such exercise")
        return
    

    print(f"{sub1}{sub2}")

main()