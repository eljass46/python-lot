def wczytaj_wynik():
    while True:
        a = int(input())
        if 0 <= a <= 100:
            return a
        print("Niepoprawny wynik")


n = int(input())

a = []
for i in range(n):
    b = wczytaj_wynik()
    a.append(b)

print(f"Wyniki: {a}")