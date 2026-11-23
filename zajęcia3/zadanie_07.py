n = int(input("Dodatnia liczba studentow: "))
b = int()
c = int()
for n in range(1, n + 1):
    a = int(input("Wynik: "))
    while a < 0 or a > 100:
        print("Niepoprawny ")
        a = int(input("Wynik: "))
    b = b + 1
    c = c + a

if b == n:
    print("Suma:", c)
    