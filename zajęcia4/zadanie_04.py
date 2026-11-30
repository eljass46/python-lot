a = int(input("Ilość liczb: "))
c = []
d = []

if (a == 0):
    while a == 0:
        break
else:
    for i in range(a):
        b = int(input())
        c.append(b)
    e = len(c)
    for n in range(e):
        if c[n] > 0:
            d.append(c[n])
    g = len(d)
    print(f"Dodatnie: {d}")
    print(f"Liczba dodatnich: {g}")