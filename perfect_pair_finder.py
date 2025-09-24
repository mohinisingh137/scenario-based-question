n=int(input())
project=list(map(int,input().split()))
k=int(input())
count=0
for i in range(len(project)):
    for j in range(i+1,n):
        if project[i]+project[j]==k:
            count+=1
print(count)

        


