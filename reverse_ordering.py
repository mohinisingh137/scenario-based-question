n = int(input())
ids = list(map(int, input().split()))
ids1 = ids[::-1]
found = False
for i in range(len(ids1)):
    if ids1[i] % 5 == 0:
        print(ids1[i], end=" ")
        found = True
if not found:
    print(-1)
