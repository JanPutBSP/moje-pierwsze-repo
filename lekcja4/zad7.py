n = int(input())
liczby=[]

for n in range(n):
    liczby.append(int(input()))

szukana = int(input())
znaleziono = False

for i in range(len(liczby)):
    if liczby[i] == szukana:
        print(f"Indeks: {i}")
   
if not znaleziono:
    print("nie znaleziono")