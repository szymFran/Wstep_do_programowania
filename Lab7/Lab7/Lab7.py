import pandas as pd

#zad 1
df = pd.read_csv('demografia.csv', decimal=',')
print(df, "\n")

#zad 2
maxPrzy = df['2022'].idxmax(skipna=True)
krajMax = df.loc[maxPrzy]
print(krajMax['KRAJE'], "\n")

#zad 3
lud = df.drop(columns=['KRAJE'])
maxPrzyrost = lud.max().max()
idxPrzyrost = lud.max().idxmax()
idx = lud[idxPrzyrost].idxmax()

print(idx, "\n")

#zad 4
pracownicy = {
    "nr" : [1, 2, 3, 4, 5],
    "imie" : ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "nazwisko" : ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "stanowisko" : ["Manager", "Programist'", "Konsultant", "Programista", "Manager"],
    "wiek" : [35, 28, 40, 30, 45],
    "pensja" : [8000, 4500, 6000, 5500, 7000]
}

# Zdefiniowanie ramki dla pracowników (ramka pracownicy)
rp = pd.DataFrame(pracownicy)

#a)
pensPracow = rp[rp["pensja"] > 5000]
print(f"Pracownicy, których wypłata przekracza 5000 zł:\n{pensPracow}\n")

#b)
sortPracow = rp.sort_values(by="wiek", ascending=True)
print(f"Pracownicy posortowali względem wieku:\n{sortPracow}\n")

#c)
groupPens = rp.groupby(by="stanowisko")["pensja"].mean()
print(f"Srednie zarobki w grupach:\n{groupPens}\n")

#d)
przedAwansem = {
    "nr" : [1, 2, 4],
    "stanowisko" : ["Programist'", "Programista", "Konsultant"]
}

# Zdefiniowanie ramki dla pracowników przed awansem (ramka awanse)
ra = pd.DataFrame(przedAwansem)

mergPracow = pd.merge(rp, ra, on="nr", how="left")

print(f"Ostatnie zmiany w stanowiskach:\n{mergPracow}\n")

#e)
mergPracow.to_csv("pracownicy.csv", index=False)

#f)
pr = pd.read_csv("pracownicy.csv")
print(pr, "\n")

#zad 5
studenci = {
    "nr_albumu" : [1, 2, 3, 4, 5],
    "imie" : ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "nazwisko" : ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "ocena" : [4.5, 3.0, 5.0, 4.0, 2.5],
    "wiek" : [22, 21, 24, 23, 25]
}

# Zdefiniowanie ramki dla  (ramka studenci)
rs = pd.DataFrame(studenci)

#a)
ocena = rs[rs["ocena"] > 4.0]
print(f"Studenci, którzy mają ocenę większą niż 4:\n{ocena}\n")

#b)
sortStud = rs.sort_values(by="wiek", ascending=True)
print(f"Studenci posortowani względem wieku:\n{sortStud}\n")

#c)
groupStud = rs.groupby(by="ocena")["wiek"].mean()
print(f"Średnia group ocen:\n{groupStud}\n")

#d)
poprawa = {
    "nr_albumu" : [2, 5],
    "ocena" : [4.0, 3.5]
}

# Zdefiniowanie ramki dla poprawy (ramka poprawa)
rp = pd.DataFrame(poprawa)

mergStud = pd.merge(rs, rp, on="nr_albumu", how="left")
print(f"Oceny po poprawce:\n{mergStud}\n")

#e)
mergStud.to_csv("studenci.csv", index=False)

#f)
pr = pd.read_csv("studenci.csv")
print(pr, "\n")

#g)
nowy_student = {
    "nr_albumu" : 6,
    "imie" : "Marcin",
    "nazwisko" : "Kapustka",
    "ocena" : 3.5,
    "wiek" : 24
}

rs.loc[len(rs)] = nowy_student
print(f"Ostatnie zmiany w grupie:\n{rs}\n")

#h)
uniqStud = rs["ocena"].unique()
print(f"Unikalna ocena to: {uniqStud}.\n")

#i)
ileStud = (rs["ocena"] == 5).sum()
print(f"Liczba ocen 5 wynosi: {ileStud}.\n")