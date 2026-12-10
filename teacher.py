n,m = map(int,input().split())
li = []
k = 0
x = 0
while len(li)<n:
    li.append(input())
for i in range(n):
    if "qiandao" not in li[i] and "easy" not in li[i] and m>0:
        x +=1
        if x==m and k==0:
            x=0
            k=1
        if k==1 and x==1:
            print(li[i])
            break
    elif "qiandao" not in li[i] and "easy" not in li[i] and m==0:
        x=1
        print(li[i])
        break
if x==0:
    print("Wo AK le")
