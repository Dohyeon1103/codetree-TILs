N = int(input())

satiesfied = False

for i in range(2, N):
    if N % i == 0:
        satiesfied = True

if satiesfied == False:
    print("P")

else:
    print("C")