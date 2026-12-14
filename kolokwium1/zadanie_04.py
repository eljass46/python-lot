n = int(input())
a = []


for i in range(n):
    b = int(input())
    a.append(b)

c = int(a[0])
d = int()
e = int()

for liczba in a:
    d += 1
    if liczba < c:
        c = liczba
        e = d 

print(f"Najmniejsza: {c}")
print(f"Indeks: {e}")

