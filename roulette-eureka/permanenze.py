"""Permanenze trascritte dagli screenshot (200 colpi ciascuna, lette riga per riga
da sinistra a destra, dall'alto in basso, esattamente come mostrate dal sito).
Ipotesi: in alto a sinistra c'è il colpo più recente (come su gamblingcounting.com)."""

def _parse(txt):
    return [int(x) for x in txt.split()]

# Screenshot 23:10 - Immersive Roulette
IMMERSIVE = _parse("""
10 24 7 2 27 33 27 22 26 23 10
19 0 3 25 0 23 22 10 10 13 19
10 9 4 29 1 11 29 22 28 22 17
27 1 14 10 32 23 13 35 32 28 16
3 27 34 24 2 7 6 2 28 11 26
29 5 26 36 5 20 1 21 33 15 30
33 14 33 22 17 33 5 2 34 18 20
3 17 34 21 32 20 17 8 21 36 35
19 19 13 30 4 16 1 24 8 9 34
5 25 1 12 21 6 3 26 24 26 28
0 14 2 20 33 19 31 25 20 12 14
22 1 27 31 9 21 33 10 14 31 19
25 3 14 30 16 0 11 12 31 35 6
15 3 35 18 19 18 30 12 19 16 18
1 6 21 18 36 12 31 33 21 3 1
21 14 3 16 2 22 3 11 21 35 19
6 10 4 34 0 27 25 6 28 3 23
0 36 1 0 7 35 28 9 36 9 8
30 27
""")

# Screenshot 23:11 - Roulette (Evolution)
EVOLUTION = _parse("""
8 1 11 28 8 0 4 1 7 4 26
33 13 33 8 5 8 33 13 18 17 14
36 2 11 4 11 10 0 26 0 23 28
33 35 23 5 19 20 34 5 24 33 34
32 28 19 12 8 33 9 22 12 35 25
11 25 33 8 17 2 25 2 26 19 7
21 16 12 18 11 12 23 10 27 28 2
22 1 19 18 16 12 9 15 24 31 31
34 30 20 9 13 2 7 9 16 25 25
16 23 35 28 35 23 5 32 29 24 33
28 29 13 25 24 32 8 22 2 24 22
8 29 8 17 17 22 29 32 3 29 24
36 18 36 10 4 34 1 16 27 36 19
1 33 35 33 24 17 17 8 23 3 32
30 2 28 17 28 29 13 18 33 26 25
22 27 22 28 6 15 35 26 16 8 5
14 12 33 2 30 35 27 5 10 29 28
30 25 6 24 17 29 18 2 11 29 26
19 31
""")

# Screenshot 23:12 - gamblingcounting.com
GAMBLINGCOUNTING = _parse("""
3 10 9 36 24 6 24 6 13 17 18
19 24 26 10 29 20 31 9 34 14 12
12 28 30 30 27 1 17 35 24 7 6
33 4 31 34 5 17 5 31 28 22 5
29 17 16 2 20 18 7 6 23 14 14
18 21 13 6 25 9 19 30 20 28 30
30 16 29 30 2 1 14 22 12 20 23
11 15 20 29 14 3 19 14 18 15 13
18 7 29 36 18 7 10 6 22 12 0
18 3 31 20 11 4 34 0 1 0 12
21 26 29 30 31 17 33 23 8 15 27
34 35 10 11 7 35 28 2 33 5 12
22 32 15 26 22 32 4 21 30 32 26
36 26 17 1 34 19 25 30 31 35 2
24 36 9 15 10 8 0 32 8 26 27
33 24 9 33 18 10 25 20 20 30 30
1 25 10 30 34 9 10 8 13 30 9
36 1 6 10 24 34 35 9 23 1 4
35 25
""")

# Ordine cronologico (dal più vecchio al più recente)
SEQUENZE = {
    "Immersive": IMMERSIVE[::-1],
    "Evolution": EVOLUTION[::-1],
    "GamblingCounting": GAMBLINGCOUNTING[::-1],
}

for _n, _s in SEQUENZE.items():
    assert len(_s) == 200, (_n, len(_s))
    assert all(0 <= x <= 36 for x in _s), _n
