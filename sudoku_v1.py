# Sudoku - verzija 1: osnovni backtracking

import time


class PrekoracenLimit(Exception):
    pass


def ucitaj(tekst):
    tekst = tekst.strip()
    if len(tekst) != 81:
        raise ValueError("Zagonetka mora imati tacno 81 znak, a ima " + str(len(tekst)))
    tabla = []
    for r in range(9):
        red = []
        for k in range(9):
            znak = tekst[r * 9 + k]
            if znak == '.' or znak == '0':
                red.append(0)
            elif znak in "123456789":
                red.append(int(znak))
            else:
                raise ValueError("Nedozvoljen znak: " + znak)
        tabla.append(red)
    return tabla


def ispisi(tabla):
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("------+-------+------")
        linija = ""
        for k in range(9):
            if k % 3 == 0 and k != 0:
                linija += "| "
            if tabla[r][k] == 0:
                linija += ". "
            else:
                linija += str(tabla[r][k]) + " "
        print(linija.rstrip())


def moze(tabla, r, k, broj):
    for i in range(9):
        if tabla[r][i] == broj:
            return False
    for i in range(9):
        if tabla[i][k] == broj:
            return False
    pr = (r // 3) * 3
    pk = (k // 3) * 3
    for i in range(pr, pr + 3):
        for j in range(pk, pk + 3):
            if tabla[i][j] == broj:
                return False
    return True


def pocetna_ispravna(tabla):
    for r in range(9):
        for k in range(9):
            broj = tabla[r][k]
            if broj != 0:
                tabla[r][k] = 0
                ok = moze(tabla, r, k, broj)
                tabla[r][k] = broj
                if not ok:
                    return False
    return True


def nadji_prazno(tabla):
    for r in range(9):
        for k in range(9):
            if tabla[r][k] == 0:
                return r, k
    return None


def rijesi(tabla, brojac, limit=None):
    brojac[0] += 1
    if limit is not None and brojac[0] > limit:
        raise PrekoracenLimit()

    polje = nadji_prazno(tabla)
    if polje is None:
        return True
    r, k = polje

    for broj in range(1, 10):
        if moze(tabla, r, k, broj):
            tabla[r][k] = broj
            if rijesi(tabla, brojac, limit):
                return True
            tabla[r][k] = 0
    return False


if __name__ == "__main__":
    zagonetka = "003020600900305001001806400008102900700000008006708200002609500800203009005010300"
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
        print("Nema resenja")
    print("Broj poziva:", brojac[0])
    print("Vrijeme: %.4f s" % (kraj - pocetak))
