n=int(input())
atten=list(map(int,input().split()))
long_absent=0
current_absent=0
for i in range(len(atten)):
    if atten[i]==0:
        current_absent+=1
        if current_absent>long_absent:
            long_absent=current_absent
    else:
        current_absent=0
print(long_absent)