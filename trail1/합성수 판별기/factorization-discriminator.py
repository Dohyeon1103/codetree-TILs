N = int(input())
satisfied = False
for i in range(2, N):
    if N % i == 0:
        satisfied = True

if satisfied == False:
    print("N")
else:
    print("C")