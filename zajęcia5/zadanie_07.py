def dodatnie(liczby):
    return [x for x in liczby if x > 0]


n = int(input())
    
b = []
for i in range(n):
    a = int(input())
    b.append(a)
        
wynik = dodatnie(b)
    
print(f"Oryginalna: {b}")
print(f"Dodatnie: {wynik}")
