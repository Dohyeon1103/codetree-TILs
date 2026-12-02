satisfied = True

for i in range(5):
    N = int(input())

    if N % 3 != 0:
        satisfied = False

if satisfied == True:
    print(1)
else:
    print(0)
