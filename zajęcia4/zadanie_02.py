a = int(input("Ilość liczb: "))
c = []

if (a == 0):
    while a == 0:
        break
else:
    for i in range(a):
        b = int(input())
        c.append(b)
    n = len(c)
    for d in range(n):
        print(c[d])