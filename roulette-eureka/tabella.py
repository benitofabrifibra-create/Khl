"""Struttura matematica della Tabella Eureka."""

ROWS, COLS = 4, 9
WHEEL = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10,
         5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]
RED = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}


def m36(x):
    """Riduce a 1..36 (36 al posto di 0)."""
    return (x - 1) % 36 + 1


# La tabella è UN solo ciclo: si parte da 3 e si somma 11 (mod 36), riga dopo riga.
TABLE = [[m36(3 + 11 * (9 * r + c)) for c in range(COLS)] for r in range(ROWS)]
POS = {TABLE[r][c]: (r, c) for r in range(ROWS) for c in range(COLS)}

BLOCK_NAMES = ["Blu", "Verde", "Rosa"]


def block(n):
    return None if n == 0 else POS[n][1] // 3


def row(n):
    return None if n == 0 else POS[n][0]


def col(n):
    return None if n == 0 else POS[n][1]


def figura(n):
    """Radice digitale (riduzione a una cifra)."""
    return None if n == 0 else (n - 1) % 9 + 1


def numbers_in_block(b):
    return [TABLE[r][c] for r in range(ROWS) for c in range(3 * b, 3 * b + 3)]


def numbers_in_row(r):
    return list(TABLE[r])


def numbers_in_col(c):
    return [TABLE[r][c] for r in range(ROWS)]


def torus_neighbors(n, include_self=True):
    r, c = POS[n]
    out = []
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == dc == 0 and not include_self:
                continue
            out.append(TABLE[(r + dr) % ROWS][(c + dc) % COLS])
    return out


def triplet(n):
    r, c = POS[n]
    b = c // 3
    return [TABLE[r][3 * b + k] for k in range(3)]


if __name__ == "__main__":
    print("Tabella ricostruita:")
    for r in TABLE:
        print(" ".join(f"{x:2d}" for x in r))
    expected = [[3, 14, 25, 36, 11, 22, 33, 8, 19],
                [30, 5, 16, 27, 2, 13, 24, 35, 10],
                [21, 32, 7, 18, 29, 4, 15, 26, 1],
                [12, 23, 34, 9, 20, 31, 6, 17, 28]]
    assert TABLE == expected, "la formula non riproduce la tabella!"
    print("OK: formula 3 + 11k (mod 36) riproduce esattamente la tabella\n")

    # vicini sul toro = offset fissi
    offs = set()
    for n in range(1, 37):
        for v in torus_neighbors(n, include_self=False):
            offs.add((v - n) % 36)
    print("Offset dei vicini sul toro (mod 36):", sorted(offs))

    print("\nColonne (figura = radice digitale):")
    for c in range(COLS):
        nums = numbers_in_col(c)
        print(f"  col {c+1}: {nums}  figura={figura(nums[0])}  somma={sum(nums)}"
              f"  rossi={sum(x in RED for x in nums)}/4  col.tappeto={set((x-1)%3+1 for x in nums)}")

    print("\nRighe:")
    for r in range(ROWS):
        nums = numbers_in_row(r)
        dz = [sum((x - 1) // 12 == d for x in nums) for d in range(3)]
        ct = [sum((x - 1) % 3 == d for x in nums) for d in range(3)]
        print(f"  riga {r+1}: somma={sum(nums)} rossi={sum(x in RED for x in nums)} "
              f"pari={sum(x%2==0 for x in nums)} dozzine={dz} colonne={ct}")

    print("\nBlocchi:")
    for b in range(3):
        nums = sorted(numbers_in_block(b))
        dz = [sum((x - 1) // 12 == d for x in nums) for d in range(3)]
        ct = [sum((x - 1) % 3 == d for x in nums) for d in range(3)]
        lo = sum(x <= 18 for x in nums)
        wpos = sorted(WHEEL.index(x) for x in nums)
        print(f"  {BLOCK_NAMES[b]:5s}: {nums}")
        print(f"         somma={sum(nums)} rossi={sum(x in RED for x in nums)} pari={sum(x%2==0 for x in nums)} "
              f"manque={lo} dozzine={dz} colonne={ct}")
        print(f"         posizioni sul cilindro: {wpos}")

    print("\nTerzine (stessa riga, stesso blocco):")
    for r in range(ROWS):
        for b in range(3):
            t = TABLE[r][3 * b:3 * b + 3]
            dz = sorted((x - 1) // 12 + 1 for x in t)
            ct = sorted((x - 1) % 3 + 1 for x in t)
            print(f"  {t}  somma={sum(t)}  dozzine={dz} colonne={ct}")

    odd_fig = {n for n in range(1, 37) if figura(n) % 2 == 1}
    print("\nNumeri a figura dispari:", sorted(odd_fig))
    print("Rossi a figura pari:", sorted(RED - odd_fig))
    print("Neri a figura dispari:", sorted(odd_fig - RED))
