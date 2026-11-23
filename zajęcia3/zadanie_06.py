n = int(input("Liczba calkowita: "))
a = int()
b = int()

while n != 0:
    a = a + n
    b = b + 1
    n = int(input())

if n == 0:
        print("Suma: ", a)
        print("Liczba wartosci: ", b)