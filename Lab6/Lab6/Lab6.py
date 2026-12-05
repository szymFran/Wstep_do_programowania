import random
import time
import datetime
import keyword
import math

#zad 4
rocznik = ["2000", "2001", "2002", "2003", "2004", "2005", "2006", "2007", "2008", "2009", "2010"]

luckyNum = random.choice(rocznik)

i = 0
while i < len(rocznik):
    if luckyNum in rocznik[i]:
        print(rocznik[i])

    i += 1

#zad 5
kula = []

i = 0
while i < 6:
    kulka = random.randint(0, 50)
    if kulka not in kula:
        kula.append(kulka)

    i += 1

print("\nWyniki losowania: ", kula, "\n")

#zad 6
def sekundnik(czas):
    while czas >= 0:
        print(czas)
        if czas == 0:
            break
        else:
            time.sleep(1)
            czas -= 1

czas = int(input("Podaj czas do wyświetlania: "))
sekundnik(czas)

#zad 7
# Zdefiniowanie dat

dzis = datetime.date.today()
lab = datetime.date(2026, 11, 2)

# Sprawdzenie ile czasu minęło od ostatnich laboratoriów

minelo = dzis - lab

if minelo == datetime.timedelta(7):
    print("\nLaboratoria odbyły się dzisiaj.\n")
elif minelo > datetime.timedelta(7):
    while  minelo > datetime.timedelta(7):
        minelo -= datetime.timedelta(days=7)

    print(f"\nOd ostatnich laboratoriów minęło: {minelo.days} dni.\n")
else:
    print(f"\nOd ostatnich laboratoriów minęło: {minelo.days} dni.\n")

# Sprawdzenie ile czasu zostało do kolokwium

kol = datetime.date(2027, 1, 20)
zostalo = kol - dzis

print(f"Do kolokwium {kol.strftime("%Y %B %d")} pozostało: {zostalo.days} dni.\n")

# zad 8
print(keyword.iskeyword("for"))
print(keyword.iskeyword("print"))
print(keyword.iskeyword("break"))
print(keyword.iskeyword("done"))
print(keyword.iskeyword("bad"), "\n")

#zad 9
print("Moduł math:\n", dir(math), "\n")
print("Moduł tuple:\n", dir(tuple), "\n")
print("Moduł keyword:\n", dir(keyword), "\n")

#zad 10
def krotka(n, l1, l2):
    a = []
    i = 0
    while i < n:
        a.append(random.randint(l1, l2))
        i += 1

    a = tuple(a)

    i = 0
    wynik = 1
    while i < n:
        wynik *= a[i]
        i += 1

    return round(wynik ** (1/n), 3)

l1 = int(input("Podaj dolny przedział: "))
l2 = int(input("Podaj górny przedział: "))

print("Średnia geometryczna w przybliżeniu wynosi: ", krotka(10, l1, l2))