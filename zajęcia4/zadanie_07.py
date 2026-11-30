a = int(input("Ilość liczb: "))
c = []

if (a == 0):
    while a == 0:
        break
else:
    for i in range(a):
        b = int(input())
        c.append(b)
    s = int(input("Szukana liczba: "))
    d = len(c)
    e = int()
    for n in range(d):
        if c[n] == s:
            print(f"Indeks: {n}")