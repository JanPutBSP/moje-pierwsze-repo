n = int(input())
liczby=[]

for i in range(n):
    liczby.append(int(input()))

najwieksza=liczby[0]
for x in liczby:
    if x > najwieksza:
        najwieksza=x

print(f"Najwieksza: {najwieksza}")
