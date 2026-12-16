n = int(input())
liczby=[]
liczby2=[]

for i in range(n):
    liczby.append(int(input()))

for x in liczby:
    if x>0:
        liczby2.append(x)


print(f"Dodatnie: {liczby2}")
print(f"Liczba dodatnich {len(liczby2)}")
