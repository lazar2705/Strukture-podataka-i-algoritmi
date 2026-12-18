# Poredjenje verzije 1 i verzije 2 na 6 zagonetki

import time
import copy
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sudoku_v1
import sudoku_v2
from sudoku_v1 import ucitaj, pocetna_ispravna, PrekoracenLimit

ZAGONETKE = [
    ("Laka", "003020600900305001001806400008102900700000008006708200002609500800203009005010300"),
    ("Srednja 1", "53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79"),
    ("Srednja 2", "1....7.9..3..2...8..96..5....53..9...1..8...26....4...3......1..4......7..7...3.."),
    ("Teska 1", "85...24..72......9..4.........1.7..23.5...9...4...........8..7..17..........36.4."),
    ("Teska 2", "4.....8.5.3..........7......2.....6.....8.4......1.......6.3.7.5..2.....1.4......"),
    ("Posebno teska", "..............3.85..1.2.......5.7.....4...1...9.......5......73..2.1........4...9"),
]

LIMIT_V1 = 1000000
BROJ_POKRETANJA = 5


def je_validno(tabla, pocetna):
    for r in range(9):
        for k in range(9):
            if pocetna[r][k] != 0 and pocetna[r][k] != tabla[r][k]:
                return False
    for r in range(9):
        if sorted(tabla[r]) != list(range(1, 10)):
            return False
    for k in range(9):
        kolona = [tabla[r][k] for r in range(9)]
        if sorted(kolona) != list(range(1, 10)):
            return False
    for pr in range(0, 9, 3):
        for pk in range(0, 9, 3):
            kv = []
            for r in range(pr, pr + 3):
                for k in range(pk, pk + 3):
                    kv.append(tabla[r][k])
            if sorted(kv) != list(range(1, 10)):
                return False
    return True


def pokreni_v1(pocetna):
    najbolje = None
    for i in range(BROJ_POKRETANJA):
        tabla = copy.deepcopy(pocetna)
        brojac = [0]
        prekinuto = False
        pocetak = time.perf_counter()
        try:
            uspjeh = sudoku_v1.rijesi(tabla, brojac, LIMIT_V1)
        except PrekoracenLimit:
            uspjeh = False
            prekinuto = True
        vrijeme = time.perf_counter() - pocetak
        if najbolje is None or vrijeme < najbolje:
            najbolje = vrijeme
    validno = uspjeh and je_validno(tabla, pocetna)
    return min(brojac[0], LIMIT_V1), najbolje, prekinuto, validno


def pokreni_v2(pocetna):
    najbolje = None
    for i in range(BROJ_POKRETANJA):
        tabla = copy.deepcopy(pocetna)
        brojac = [0]
        pocetak = time.perf_counter()
        uspjeh = sudoku_v2.rijesi(tabla, brojac)
        vrijeme = time.perf_counter() - pocetak
        if najbolje is None or vrijeme < najbolje:
            najbolje = vrijeme
    validno = uspjeh and je_validno(tabla, pocetna)
    return brojac[0], najbolje, False, validno


def nacrtaj(rezultati):
    imena = [r[0] for r in rezultati]
    x = list(range(len(imena)))
    sirina = 0.38
    boja1 = "#d1495b"
    boja2 = "#2e86ab"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    paneli = [(ax1, 1, 5, "Broj rekurzivnih poziva"),
              (ax2, 2, 6, "Vrijeme izvrsavanja [s]")]
    for ax, i1, i2, naslov in paneli:
        for j in range(len(rezultati)):
            v1 = rezultati[j][i1]
            v2 = rezultati[j][i2]
            prekinuto = rezultati[j][3]
            ax.bar(x[j] - sirina / 2, v1, sirina, color=boja1,
                   hatch="///" if prekinuto else None,
                   edgecolor="black" if prekinuto else boja1, linewidth=0.6)
            ax.bar(x[j] + sirina / 2, v2, sirina, color=boja2, edgecolor=boja2)
        ax.set_yscale("log")
        ax.set_title(naslov)
        ax.set_xticks(x)
        ax.set_xticklabels(imena, rotation=20)
        ax.grid(axis="y", which="major", alpha=0.3)
        ax.set_axisbelow(True)

    from matplotlib.patches import Patch
    legenda = [Patch(facecolor=boja1, label="v1 (osnovni backtracking)"),
               Patch(facecolor=boja1, hatch="///", edgecolor="black",
                     label="v1 prekinut (limit 1 000 000 poziva)"),
               Patch(facecolor=boja2, label="v2 (skupovi + najmanje kandidata)")]
    fig.legend(handles=legenda, loc="lower center", ncol=3, frameon=False)
    fig.suptitle("Poredjenje verzije 1 i verzije 2 (logaritamska skala)")
    fig.tight_layout(rect=(0, 0.07, 1, 0.95))
    fig.savefig("grafik_poredjenje.png", dpi=150)
    plt.close(fig)


def main():
    rezultati = []
    for ime, tekst in ZAGONETKE:
        pocetna = ucitaj(tekst)
        if not pocetna_ispravna(pocetna):
            print(ime, "- zadate cifre se sudaraju, preskacem")
            continue
        p1, t1, prek1, ok1 = pokreni_v1(pocetna)
        p2, t2, prek2, ok2 = pokreni_v2(pocetna)
        rezultati.append((ime, p1, t1, prek1, ok1, p2, t2, ok2))
        print(ime, "gotovo", flush=True)

    print()
    print("%-14s | %10s | %10s | %-9s | %8s | %10s | %-9s" %
          ("Zagonetka", "v1 pozivi", "v1 vrijeme", "v1 status", "v2 pozivi", "v2 vrijeme", "v2 status"))
    print("-" * 90)
    for ime, p1, t1, prek1, ok1, p2, t2, ok2 in rezultati:
        if prek1:
            s1 = "prekinut"
        elif ok1:
            s1 = "ispravno"
        else:
            s1 = "GRESKA"
        s2 = "ispravno" if ok2 else "GRESKA"
        print("%-14s | %10d | %9.4fs | %-9s | %8d | %9.4fs | %-9s" %
              (ime, p1, t1, s1, p2, t2, s2))

    with open("rezultati.csv", "w", encoding="utf-8") as f:
        f.write("zagonetka;v1_pozivi;v1_vrijeme;v1_prekinut;v1_ispravno;v2_pozivi;v2_vrijeme;v2_ispravno\n")
        for r in rezultati:
            f.write("%s;%d;%.6f;%s;%s;%d;%.6f;%s\n" % r)

    nacrtaj(rezultati)
    print("\nGrafik sacuvan u grafik_poredjenje.png")


if __name__ == "__main__":
    main()
