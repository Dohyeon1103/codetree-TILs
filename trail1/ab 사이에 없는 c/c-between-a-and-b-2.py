num = input().split()
a, b, c = int(num[0]), int(num[1]), int(num[2])

satisfied = False

for i in range(a, b+1):
    if i % c == 0:
        satisfied = True

if satisfied == False:
    print("YES")
else:
    print("NO")