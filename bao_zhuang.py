n,m,s=map(int,input().split())
li = []
while len(li) < n:
    li.append(input())
lis = list(map(int,input().split()))
lis.pop()
lix = []
for i in lis:
    if i>0 and len(lix)<s and len(li[i-1])>0:
        lix.append(li[i-1][0])
        li[i-1] = li[i-1][1:]
    elif i>0 and len(lix)>=s and len(li[i-1])>0:
        print(lix[-1],end="")
        lix.pop()
        lix.append(li[i-1][0])
        li[i-1] = li[i-1][1:]    
    elif i==0 and len(lix)>0:
        print(lix[-1],end="")
        lix.pop()
