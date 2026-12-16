n = int(input())
wyniki=[]

for n in range(n):
    wynik=int(input())
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = (int(input()))
    wyniki.append(wynik)

suma=0
zaliczenia=0

for x in wyniki:
    suma+=x
    if x>=50:
        zaliczenia+=1 

srednia = suma / len(wyniki)

print(f"Wyniik: {wyniki}")
print(f"Srednia :{srednia}")
print(f"Liczba zaliczen: {zaliczenia}")