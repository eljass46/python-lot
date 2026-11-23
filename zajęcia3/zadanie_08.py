n = int(input("Dodatnia liczba calkowita: "))
c = int()
d = int()

for i in range(1, n + 1):
    print("Podaj kwadrat: ", i)
    a = int(input(":"))
    b = i ** 2
    if a == b:
        print("Poprawna")
        c = c + 1
    else:
        while d < 3:
            print("Bledna")
            a = int(input("::"))
            d = d + 1
            if a == b:
                print("Poprawna")
                c = c + 1
                d = 0
            print("Poprawne: ", b)
            break

print("Poprawnie: ", c)