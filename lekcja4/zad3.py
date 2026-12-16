n = int(input())
liczby=[]

for i in range(n):
    liczby.append(int(input()))

suma=0
for x in liczby:
    suma +=x

Średnia = suma/len(liczby)
print(f"Suma: {suma}")
print(f"Średnia: {Średnia}")