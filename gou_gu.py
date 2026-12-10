n = int(input())
li1 = []
li2 = []
for i in range(n+1):
    li1.append((2*(n)**2+n)+i)
for i in range(n):
    li2.append((2*(n)**2+2*n+1)+i)
print(*li1, sep='^2 + ',end = '^2 =')
print()
print(*li2, sep='^2 + ',end = '^2')
