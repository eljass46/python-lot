def wczytaj_wynik():
    while True:
        a = int(input())
        if 0 <= a <= 100:
            return a
        print("Niepoprawny wynik")

def suma_liczb(a):
    b = 0
    for c in a:
        b += c
    return b

def srednia(wyniki):
    return suma_liczb(wyniki) / len(wyniki)

def liczba_zaliczen(wyniki):
    a = 0
    for b in wyniki:
        if b >= 50:
            a += 1
    return a

n = int(input())

a = []

for i in range(n):
    a.append(wczytaj_wynik())

print(f"Wyniki: {a}")
print(f"Średnia: {srednia(a)}")
print(f"Liczba zaliczeń: {liczba_zaliczen(a)}")