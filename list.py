n,m = map(int,input().split())
li1 = input().split()
li2 = []
li3 = []
li4 = []
li5 = []
li6 = []
while m>0:
    x = []
    x = input().split()
    li2.append(x)
    m-=1
for i in li2:
    if i[0]=="A":
        li1.append(i[1])
    elif i[0]=="D":
        if i[1] in li1:
            li1.remove(i[1])
            li3.append(i[1])
li3.sort()
print(*li1)
for i in li3:
    if i not in li4:
        li4.append(i)
        li5.append(li3.count(i))
for i in range(len(li5)):
    li6.append(li4[i]+" "+str(li5[i]))
[print(i) for i in li6]
