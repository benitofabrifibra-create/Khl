"""Decifrazione della Tabella Eureka e verifica delle tabelle ausiliarie."""

# Griglia centrale 4x9 come nella foto
GRIGLIA = [
    [3, 14, 25, 36, 11, 22, 33, 8, 19],
    [30, 5, 16, 27, 2, 13, 24, 35, 10],
    [21, 32, 7, 18, 29, 4, 15, 26, 1],
    [12, 23, 34, 9, 20, 31, 6, 17, 28],
]

VERTIBILI = {1: 10, 2: 20, 3: 30, 4: 4, 5: 14, 6: 24, 7: 34, 8: 8, 9: 18, 10: 28,
             11: 19, 12: 21, 13: 31, 14: 5, 15: 15, 16: 25, 17: 35, 18: 9,
             19: 11, 20: 2, 21: 12, 22: 29, 23: 32, 24: 6, 25: 16, 26: 26,
             27: 36, 28: 10, 29: 22, 30: 3, 31: 13, 32: 23, 33: 3, 34: 7,
             35: 17, 36: 27}
# (nella foto 3 compare due volte: 3-30 e 3-33)

ROSSI = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}
BLOCCHI = {"blu": [0, 1, 2], "verde": [3, 4, 5], "rosa": [6, 7, 8]}


def m36(x):
    r = x % 36
    return 36 if r == 0 else r


def figura(n):
    """Radice numerica (Lotto): n mod 9, con 9 al posto di 0."""
    r = n % 9
    return 9 if r == 0 else r


POS = {GRIGLIA[r][c]: (r, c) for r in range(4) for c in range(9)}


def blocco(n):
    c = POS[n][1]
    return next(k for k, v in BLOCCHI.items() if c in v)


# Mosse sul toro (aritmetica): destra +11, giu' -9, diagonale \ +2, diagonale / +20
MOSSE = {"orizz": (11, 25), "vert": (9, 27), "diag\\": (2, 34), "diag/": (20, 16)}


def vicini(n):
    """Gli 8 vicini di n sulla tabella-toro."""
    return sorted({m36(n + d) for p in MOSSE.values() for d in p})


def verifica():
    out = []
    # 1) ogni riga e' la progressione +11 mod 36
    seq = [x for riga in GRIGLIA for x in riga]
    assert sorted(seq) == list(range(1, 37))
    assert all(m36(seq[i] + 11) == seq[(i + 1) % 36] for i in range(36))
    out.append("Le 36 caselle lette riga per riga sono la catena n -> n+11 (mod 36), un ciclo unico.")
    # 2) colonne = stessa figura
    for c in range(9):
        figs = {figura(GRIGLIA[r][c]) for r in range(4)}
        assert len(figs) == 1
    out.append("Ogni colonna contiene i 4 numeri con la stessa figura (radice): "
               + ", ".join(f"col{c+1}=F{figura(GRIGLIA[0][c])}" for c in range(9)))
    # 3) giu' = -9, diagonale \ = +2, diagonale / = +20
    for r in range(4):
        for c in range(9):
            n = GRIGLIA[r][c]
            assert GRIGLIA[(r + 1) % 4][c] == m36(n - 9)
            if c < 8:
                assert GRIGLIA[(r + 1) % 4][c + 1] == m36(n + 2)
                assert GRIGLIA[(r - 1) % 4][c + 1] == m36(n + 20)
    out.append("Giu' = -9, diagonale verso basso-destra = +2, diagonale verso alto-destra = +20.")
    # 4) sostituzioni +/-20 = diagonale /
    out.append("Le 'sostituzioni +/-20' sono esattamente la diagonale / della tabella.")
    # 5) vertibili = stessa colonna
    stessa_col = [n for n, v in VERTIBILI.items() if POS[n][1] == POS[v][1]]
    diversi = [(n, v) for n, v in VERTIBILI.items() if POS[n][1] != POS[v][1]]
    out.append(f"Vertibili nella stessa colonna: {len(stessa_col)}/36; eccezioni: {diversi}")
    # 6) colori
    for b, cols in BLOCCHI.items():
        nums = [GRIGLIA[r][c] for r in range(4) for c in cols]
        out.append(f"Blocco {b}: {sorted(nums)} -> rossi {sum(n in ROSSI for n in nums)}/12")
    dispari = {n for n in range(1, 37) if figura(n) % 2 == 1}
    out.append(f"Figura dispari ma nero: {sorted(dispari - ROSSI)}; figura pari ma rosso: {sorted(ROSSI - dispari)}")
    # 7) rapporto con le colonne del tappeto (mod 3)
    for c in range(9):
        out.append(f"  colonna tabella {c+1} (F{figura(GRIGLIA[0][c])}) -> colonna tappeto {((GRIGLIA[0][c]-1) % 3)+1}")
    return out


if __name__ == "__main__":
    for riga in verifica():
        print(riga)
    print("vicini di 3:", vicini(3))
