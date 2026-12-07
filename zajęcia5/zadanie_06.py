a = []



d = int(input("Ilość liczb: "))

if (d == 0):
    while d == 0:
        break
else:
    for i in range(d):
        g = int(input())
        a.append(g)



def suma_liczb(liczby):
    c = int()
    b = len(liczby)
    if (b == 0):
        return(0)
    else:
        for i in range(b):
            o = int(i)
            c = c + liczby[o]
        return(c)
           
print(suma_liczb(a))

