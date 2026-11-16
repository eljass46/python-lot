a = int(input("Liczba punktów:"))

if a >= 10:
    print("Zaliczone")
else:
    print("Niezaliczone")
    print("Brakuje punktów:", 10 - a)