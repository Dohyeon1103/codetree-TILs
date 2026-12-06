N = int(input())

for i in range(0,N):
    for j in range(0,i+1):
        print("*",end="")
    print()
    print()

for i in range(N-1,0,-1):
    for j in range(0,i):
        print("*", end = "")
    print()
    print()