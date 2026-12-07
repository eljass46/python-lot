d = []
e = []

def ocena(punkty):
    if punkty < 55:
        return 2
    if punkty < 70:
        return 3
    if punkty < 90:
        return 4
    return 5

for i in range(3):
    a = str(input("imie: "))
    b = int(input("wynik: "))
    c = ocena(b)
    d.append(a)
    e.append(c)

for h in range(3):
    o = int(h)
    print(f"{d[o]}: {e[o]}")