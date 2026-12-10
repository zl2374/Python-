n =int(input())
li = []
lis = []
for i in range(n):
    x,y = input().split()
    a = list(map(int,x.split(":")))
    b = list(map(int,y.split(":")))
    x=3600*a[0]+60*a[1]+a[2]
    y=3600*b[0]+60*b[1]+b[2]
    lis.append([x,y])
lis.sort(key=lambda t:t[1])    
for i,k in lis:
    conflict = False
    for j in li:
        if i<j[1] and j[0]<k:
            conflict = True
            break
    if not conflict:
        li.append([i,k])            
print(len(li))
