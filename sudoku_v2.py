# Sudoku - verzija 2: skupovi i polje sa najmanje kandidata

import time
from sudoku_v1 import ucitaj, ispisi, pocetna_ispravna

SVE_CIFRE = {1, 2, 3, 4, 5, 6, 7, 8, 9}


def kvadrat(r, k):
    return (r // 3) * 3 + k // 3


def napravi_skupove(tabla):
    redovi = [set() for i in range(9)]
    kolone = [set() for i in range(9)]
    kvadrati = [set() for i in range(9)]
    for r in range(9):
        for k in range(9):
            broj = tabla[r][k]
            if broj != 0:
                redovi[r].add(broj)
                kolone[k].add(broj)
                kvadrati[kvadrat(r, k)].add(broj)
    return redovi, kolone, kvadrati


def kandidati(r, k, redovi, kolone, kvadrati):
    zauzeto = redovi[r] | kolone[k] | kvadrati[kvadrat(r, k)]
    return sorted(SVE_CIFRE - zauzeto)


def nadji_najbolje(tabla, prazna, redovi, kolone, kvadrati):
    najbolje = None
    najbolji_kand = None
    for r, k in prazna:
        if tabla[r][k] == 0:
            kand = kandidati(r, k, redovi, kolone, kvadrati)
            if najbolje is None or len(kand) < len(najbolji_kand):
                najbolje = (r, k)
                najbolji_kand = kand
                if len(kand) <= 1:
                    break
    return najbolje, najbolji_kand


def rijesi_rek(tabla, prazna, redovi, kolone, kvadrati, brojac):
    brojac[0] += 1
    polje, kand = nadji_najbolje(tabla, prazna, redovi, kolone, kvadrati)
    if polje is None:
        return True
    r, k = polje
    kv = kvadrat(r, k)

    for broj in kand:
        tabla[r][k] = broj
        redovi[r].add(broj)
        kolone[k].add(broj)
        kvadrati[kv].add(broj)
        if rijesi_rek(tabla, prazna, redovi, kolone, kvadrati, brojac):
            return True
        tabla[r][k] = 0
        redovi[r].remove(broj)
        kolone[k].remove(broj)
        kvadrati[kv].remove(broj)
    return False


def rijesi(tabla, brojac):
    redovi, kolone, kvadrati = napravi_skupove(tabla)
    prazna = []
    for r in range(9):
        for k in range(9):
            if tabla[r][k] == 0:
                prazna.append((r, k))
    return rijesi_rek(tabla, prazna, redovi, kolone, kvadrati, brojac)


if __name__ == "__main__":
    zagonetka = "..............3.85..1.2.......5.7.....4...1...9.......5......73..2.1........4...9"
    tabla = ucitaj(zagonetka)
    ispisi(tabla)
    print()
    if not pocetna_ispravna(tabla):
        print("Zadate cifre se sudaraju, zagonetka nema resenja")
        raise SystemExit
    brojac = [0]
    pocetak = time.perf_counter()
    uspjeh = rijesi(tabla, brojac)
    kraj = time.perf_counter()
    if uspjeh:
        ispisi(tabla)
    else:
        print("Nema rjesenja")
    print("Broj poziva:", brojac[0])
    print("Vrijeme: %.4f s" % (kraj - pocetak))
