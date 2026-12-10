a1,a2,n = map(int,input().split())
li = [a1,a2]
for i in range(n):
    if li[i]*li[i+1]>=10:
        li.append((li[i]*li[i+1])//10)
        li.append((li[i]*li[i+1])%10)
    else:
        li.append(li[i]*li[i+1])
print(*li[:n])
