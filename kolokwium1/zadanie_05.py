n = int(input())
a = []

for i in range(n):
    b = int(input())
    while b < 0 or b > 100:
        print("Niepoprawny wynik")
        b = int(input())
    a.append(b)

p = int(input())
c = int()
d = int()

for wynik in a:
    if wynik < p:
        c += wynik
        d += 1

print(f"Wyniki: {a}")
print(f"Poniżej progu: {d}")
print(f"Suma poniżej progu: {c}")