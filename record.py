li = []
for i in range(10086):
    x = int(input())
    if x!=1 and x!=0:
        break
    li.append(x)
[print(li[:j].count(1)) for j in range(len(li)) if li[j]==0 ]
