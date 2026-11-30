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
    e = int()
    for n in range(d):
        e = (e + c[n])
        g = (e/d)
    print(f"Suma: {e}")
    print(f"Średnia: {g}")