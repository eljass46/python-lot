def czy_parzysta(liczba):
    a = bool()
    if (liczba % 2 == 1):
        return(a == True)
    else:
        return(a == False)

b = int(input())

print(czy_parzysta(b))