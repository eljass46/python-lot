ia = input()
wa = int(input())
ib = input()
wb = int(input())
ic = input()
wc = int(input())

if wa < 54:
    o1 = int(2)
elif 55 < wa < 69:
    o1 = int(3)
elif 70 < wa < 89:
    o1 = int(4)
else:
    o1 =int(5)

if wb < 54:
    o2 = int(2)
elif 55 < wb < 69:
    o2 = int(3)
elif 70 < wb < 89:
    o2 = int(4)
else:
    o2 =int(5)

if wc < 54:
    o3 = int(2)
elif 55 < wc < 69:
    o3 = int(3)
elif 70 < wc < 89:
    o3 = int(4)
else:
    o3 =int(5)

print(f"{ia}: {o1}")
print(f"{ib}: {o2}")
print(f"{ic}: {o3}")