class Diak:
    def __init__(self, nev, osztaly, atlag):
        self.nev = nev
        self.osztaly_str = osztaly  # pl. "10A"
        # csak a szám rész (évfolyam)
        self.osztaly = int(''.join(filter(str.isdigit, osztaly)))
        self.atlag = float(atlag)


diakok = []

try:
    with open("diak.txt", "r", encoding="utf-8") as f:
        sorok = f.readlines()

    if len(sorok) == 0:
        print("A diak.txt fájl üres!")
        exit()

    for sor in sorok:
        nev, osztaly, atlag = sor.strip().split(";")
        diak = Diak(nev, osztaly, atlag)
        diakok.append(diak)

except FileNotFoundError:
    print("A diak.txt fájl nem található!")
    exit()

letszam = len(diakok)
print(f"A csoport létszáma: {letszam} fő")

osszeg = sum(d.atlag for d in diakok)
csoport_atlag = osszeg / letszam
print(f"A csoport átlaga: {csoport_atlag:.2f}")


legjobb = max(diakok, key=lambda d: d.atlag)
print(f"A legjobb tanuló: {legjobb.nev} ({legjobb.osztaly_str}), átlaga: {legjobb.atlag}")


meglevok = set(d.osztaly for d in diakok)
hianyzok = []

for evf in range(9, 13):
    if evf not in meglevok:
        hianyzok.append(evf)

if len(hianyzok) == 0:
    print("Minden évfolyamból (9-12) van tanuló.")
else:
    print("Hiányzó évfolyam(ok):", ", ".join(map(str, hianyzok)))