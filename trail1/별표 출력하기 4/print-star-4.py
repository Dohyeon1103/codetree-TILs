N = int(input())

for i in range(N,0, -1):
    for j in range(0,i):
        print("* ", end = "")
    print()

for i in range(2,N+1):
    for j in range(0,i):
        print("* ", end = "")
    print()