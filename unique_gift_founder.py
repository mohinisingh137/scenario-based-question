n = int(input())
codes = list(map(int, input().split()))

unique_codes = []
for code in codes:
    if codes.count(code) == 1:
        unique_codes.append(code)

if unique_codes:
    print(unique_codes , end=" ")
else:
    print(-1)
