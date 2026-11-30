a = int(input("Licba studentów: "))
c = []

if (a == 0):
    while a == 0:
        break
else:
    for i in range(a):
        b = int(input("Wynik: "))
        while b < 0 or a > 100:
            print("Niepoprawny wynik")
            b = int(input("Wynik: "))
        c.append(b)
    print(f"Wyniki: {c}")
    d = len(c)
    e = int()
    h = int()
    for n in range(d):
        e = (e + c[n])
        g = (e/d)
        if c[n] >= 50:
            h = (h + 1)
    print(f"Średnia: {g}")
    print(f"Licba zaliczeń: {h}")