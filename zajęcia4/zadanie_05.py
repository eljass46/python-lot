a = int(input("Ilość liczb: "))
c = []

if (a == 0):
    while a == 0:
        break
else:
    for i in range(a):
        b = int(input())
        c.append(b)
    d = len(c)
    e = int(c[0])
    for n in range(d):
        if c[n] > e:
            e = c[n]
    print(f"Największa: {e}")