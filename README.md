# Sudoku solver i backtracking

Projekat iz predmeta **Strukture podataka i algoritmi**.

Dvije verzije rešavača sudokua u Pythonu, zasnovane na rekurziji i backtrackingu:

- `sudoku_v1.py` – osnovni backtracking: polja se popunjavaju redom, a provjera prolazi kroz red, kolonu i kvadrat. Učitavanje provjerava ulaz, a `pocetna_ispravna` provjerava da se zadate cifre ne sudaraju.
- `sudoku_v2.py` – skupovi za redove, kolone i kvadrate (provjera O(1)), lista praznih polja i izbor polja sa najmanje kandidata (MRV).
- `eksperiment.py` – poređenje obje verzije na 6 zagonetki (broj rekurzivnih poziva i vrijeme, najmanje od 5 pokretanja). Za v1 važi limit od 1 000 000 poziva, a svako rješenje se provjerava funkcijom `je_validno`.

## Pokretanje

Potrebni su Python 3 i matplotlib (`pip install matplotlib`).

```powershell
python sudoku_v1.py
python sudoku_v2.py
python eksperiment.py
```

`eksperiment.py` traje oko minut i po. Rezultate ispisuje u tabeli i čuva ih u `rezultati.csv` i `grafik_poredjenje.png`.

## Rezultati

| Zagonetka     | v1 pozivi | v1 vrijeme [s] | v1 status | v2 pozivi | v2 vrijeme [s] |
|---------------|----------:|---------------:|-----------|----------:|---------------:|
| Laka          |       201 |         0,0010 | riješeno  |        50 |         0,0004 |
| Srednja 1     |     4 209 |         0,0217 | riješeno  |        52 |         0,0004 |
| Srednja 2     |     8 970 |         0,0469 | riješeno  |       220 |         0,0020 |
| Teška 1       |   335 638 |         2,0469 | riješeno  |     4 876 |         0,0465 |
| Teška 2       | 1 000 000 |         6,3323 | prekinut  |       719 |         0,0101 |
| Posebno teška | 1 000 000 |         6,1789 | prekinut  |    58 234 |         1,3894 |

Sva pronađena rješenja su ispravna. v1 je na zagonetkama „Teška 2” i „Posebno teška” prekinut nakon milion poziva, bez rješenja. v2 rješava sve zagonetke, uz 4 do preko 1 300 puta manje poziva. Vremena zavise od računara (ovdje Windows 11, Python 3.14), a broj poziva je uvijek isti.

![Poređenje](grafik_poredjenje.png)

## Napomena

Napredniji dijelovi koda (skupovi i heuristika MRV u `sudoku_v2.py`, mjerenje i provjera u `eksperiment.py`, crtanje grafika i generisanje prezentacije) izrađeni su uz pomoć AI alata Claude (Anthropic).
