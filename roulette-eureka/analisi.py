"""Analogie tra permanenze reali e Tabella Eureka + backtest dei metodi."""
import math
from collections import Counter
from permanenze import TAVOLI, cronologica
from eureka import GRIGLIA, VERTIBILI, ROSSI, POS, BLOCCHI, m36, figura, blocco, vicini

NOMI = list(TAVOLI)


def binom_z(k, n, p):
    if n == 0:
        return float("nan")
    return (k - n * p) / math.sqrt(n * p * (1 - p))


def p_bilaterale(z):
    return math.erfc(abs(z) / math.sqrt(2))


def chi2_p(obs, exp):
    """chi-quadro e p-value approssimato (Wilson-Hilferty)."""
    chi = sum((o - e) ** 2 / e for o, e in zip(obs, exp))
    k = len(obs) - 1
    zz = ((chi / k) ** (1 / 3) - (1 - 2 / (9 * k))) / math.sqrt(2 / (9 * k))
    return chi, 0.5 * math.erfc(zz / math.sqrt(2))


CLASSI_MOSSA = {
    "ripetizione (0)": {0},
    "verticale (+-9)": {9, 27},
    "stessa colonna a 2 righe (18)": {18},
    "orizzontale (+-11)": {11, 25},
    "diagonale \\ (+-2)": {2, 34},
    "diagonale / (+-20) = sostituzione": {16, 20},
}


def mosse(seq, lag=1):
    """differenze (b-a) mod 36 tra uscite non-zero distanti 'lag'."""
    d = []
    for i in range(len(seq) - lag):
        a, b = seq[i], seq[i + lag]
        if a and b:
            d.append((b - a) % 36)
    return d


def sezione_mosse(out):
    out.append("## 1. Spostamenti sulla tabella tra un colpo e il successivo\n")
    out.append("Per ogni coppia di uscite consecutive (zero escluso) calcolo lo spostamento "
               "d = (b - a) mod 36, cioe' che 'mossa' ha fatto la pallina sulla Tabella Eureka. "
               "Se la roulette e' casuale ogni d ha probabilita' 1/36.\n")
    for lag in (1, 2, 3):
        out.append(f"### Distanza {lag} colpo/i\n")
        out.append("| Mossa | " + " | ".join(f"{n} oss/att" for n in NOMI) + " | Totale oss/att | z |")
        out.append("|---|" + "---|" * (len(NOMI) + 2))
        ds = {n: mosse(cronologica(n), lag) for n in NOMI}
        for nome, cl in CLASSI_MOSSA.items():
            cells, tot_o, tot_e = [], 0, 0
            for n in NOMI:
                o = sum(x in cl for x in ds[n])
                e = len(ds[n]) * len(cl) / 36
                cells.append(f"{o}/{e:.1f}")
                tot_o += o
                tot_e += e
            ntot = sum(len(ds[n]) for n in NOMI)
            z = binom_z(tot_o, ntot, len(cl) / 36)
            out.append(f"| {nome} | " + " | ".join(cells) + f" | {tot_o}/{tot_e:.1f} | {z:+.2f} |")
        tutti = [x for n in NOMI for x in ds[n]]
        c = Counter(tutti)
        obs = [c[d] for d in range(36)]
        chi, p = chi2_p(obs, [len(tutti) / 36] * 36)
        top = sorted(range(36), key=lambda d: -c[d])[:5]
        out.append(f"\nChi-quadro su tutti i 36 spostamenti: {chi:.1f} (35 g.l.), p = {p:.2f}. "
                   f"Spostamenti piu' frequenti: " + ", ".join(f"d={d} ({c[d]})" for d in top) + "\n")


def sezione_distribuzioni(out):
    out.append("## 2. Distribuzione per figura (colonna Eureka), blocco e riga\n")
    for etichetta, f, categorie in (
        ("Figura/colonna", figura, list(range(1, 10))),
        ("Blocco", blocco, list(BLOCCHI)),
        ("Riga tabella", lambda n: POS[n][0] + 1, [1, 2, 3, 4]),
    ):
        out.append(f"### {etichetta}\n")
        out.append("| Tavolo | " + " | ".join(str(k) for k in categorie) + " | chi2 p |")
        out.append("|---|" + "---|" * (len(categorie) + 1))
        for n in NOMI:
            nz = [x for x in TAVOLI[n] if x]
            c = Counter(f(x) for x in nz)
            pesi = [sum(1 for x in range(1, 37) if f(x) == k) / 36 for k in categorie]
            obs = [c[k] for k in categorie]
            _, p = chi2_p(obs, [len(nz) * w for w in pesi])
            out.append(f"| {n} | " + " | ".join(str(o) for o in obs) + f" | {p:.2f} |")
        out.append("")


def sezione_vertibili(out):
    out.append("## 3. Vertibili, sostituzioni e ripetizioni nel colpo successivo\n")
    out.append("| Tavolo | coppie | b = vertibile(a) | b = a+-20 | b = a | atteso per singolo numero |")
    out.append("|---|---|---|---|---|---|")
    for n in NOMI:
        s = cronologica(n)
        cp = [(s[i], s[i + 1]) for i in range(len(s) - 1) if s[i]]
        v = sum(b == VERTIBILI[a] for a, b in cp)
        sost = sum(b in (m36(a + 20), m36(a - 20)) for a, b in cp)
        rip = sum(a == b for a, b in cp)
        out.append(f"| {n} | {len(cp)} | {v} | {sost} (att {2*len(cp)/37:.1f}) | {rip} | {len(cp)/37:.1f} |")
    out.append("")


# ------------------------------------------------------------------ metodi
def metodo_croce(storia):
    """Dopo X: gioca gli 8 vicini di X sulla tabella (+-2, +-9, +-11, +-20)."""
    x = storia[-1]
    return vicini(x) if x else None


def metodo_colonna(storia):
    """Dopo X: gioca i 4 numeri della colonna Eureka di X (stessa figura)."""
    x = storia[-1]
    if not x:
        return None
    return sorted(GRIGLIA[r][POS[x][1]] for r in range(4))


def metodo_ponte(storia):
    """Dopo X: gioca X, il vertibile di X e i due sostituti +-20."""
    x = storia[-1]
    if not x:
        return None
    return sorted({x, VERTIBILI[x], m36(x + 20), m36(x - 20)})


def metodo_vettore(storia):
    """Dopo a -> b: la pallina 'prosegue' sulla tabella con lo stesso vettore.
    Punto atteso c = b + (b - a); gioca c e i suoi 8 vicini (9 numeri)."""
    if len(storia) < 2:
        return None
    a, b = storia[-2], storia[-1]
    if not a or not b or a == b:
        return None
    c = m36(2 * b - a)
    return sorted({c, *vicini(c)})


def metodo_blocco_rimbalzo(storia):
    """Se gli ultimi due colpi cadono nello stesso blocco (blu/verde/rosa), gioca quel blocco (12 numeri)."""
    if len(storia) < 2:
        return None
    a, b = storia[-2], storia[-1]
    if not a or not b or blocco(a) != blocco(b):
        return None
    cols = BLOCCHI[blocco(b)]
    return sorted(GRIGLIA[r][c] for r in range(4) for c in cols)


def metodo_triangolo(storia):
    """Se gli ultimi due numeri sono vicini sulla tabella, gioca le caselle vicine a entrambi (chiudono il triangolo)."""
    if len(storia) < 2:
        return None
    a, b = storia[-2], storia[-1]
    if not a or not b or b not in vicini(a):
        return None
    d = (b - a) % 36
    # caselle che formano un parallelogramma unitario con a,b
    cand = set()
    for d2 in (2, 9, 11, 20, 34, 27, 25, 16):
        if d2 in (d, (36 - d) % 36):
            continue
        cand.add(m36(a + d2))
        cand.add(m36(b + d2))
    comuni = sorted(x for x in cand if x in vicini(a) and x in vicini(b))
    return comuni or None


METODI = {
    "A. Croce Eureka (8 vicini)": metodo_croce,
    "B. Colonna/figura (4 numeri)": metodo_colonna,
    "C. Ponte vertibile+sostituzioni (<=4)": metodo_ponte,
    "D. Vettore (prosecuzione, 9 numeri)": metodo_vettore,
    "E. Blocco ripetuto (12 numeri)": metodo_blocco_rimbalzo,
    "F. Triangolo (vicini comuni)": metodo_triangolo,
}


def backtest(metodo, seq):
    giocate = vinte = 0
    netto = 0
    puntati = 0
    attesa_hit = 0.0
    for i in range(1, len(seq)):
        bet = metodo(seq[:i])
        if not bet:
            continue
        giocate += 1
        puntati += len(bet)
        attesa_hit += len(bet) / 37
        if seq[i] in bet:
            vinte += 1
            netto += 36 - len(bet)
        else:
            netto -= len(bet)
    return giocate, vinte, attesa_hit, puntati, netto


def sezione_metodi(out):
    out.append("## 4. Backtest dei metodi ricavati dalla tabella\n")
    out.append("Puntata: 1 pezzo per numero, pagamento 35:1, un solo colpo per segnale, nessuna progressione. "
               "'Netto' e' in pezzi. 'Atteso' = vincite che darebbe il puro caso.\n")
    for nome, m in METODI.items():
        out.append(f"### {nome}\n")
        out.append(f"_{m.__doc__.strip().splitlines()[0]}_\n")
        out.append("| Tavolo | giocate | vinte | attese | pezzi puntati | netto | resa | z |")
        out.append("|---|---|---|---|---|---|---|---|")
        tg = tv = tp = tn = 0
        ta = 0.0
        for n in NOMI:
            g, v, a, p, net = backtest(m, cronologica(n))
            z = (v - a) / math.sqrt(a * (1 - a / g)) if g else float("nan")
            out.append(f"| {n} | {g} | {v} | {a:.1f} | {p} | {net:+d} | {net/p*100:+.1f}% | {z:+.2f} |")
            tg, tv, ta, tp, tn = tg + g, tv + v, ta + a, tp + p, tn + net
        z = (tv - ta) / math.sqrt(ta * (1 - ta / tg))
        out.append(f"| **Totale** | {tg} | {tv} | {ta:.1f} | {tp} | {tn:+d} | {tn/tp*100:+.1f}% | {z:+.2f} |\n")


def sezione_ottimizzazione(out):
    """Cerco il 'miglior' insieme di 4 spostamenti su un tavolo e lo provo sugli altri due."""
    out.append("## 5. Prova anti-illusione: ottimizzo su un tavolo, verifico sugli altri\n")
    out.append("Per ciascun tavolo cerco i 4 spostamenti d (mod 36) che dopo un'uscita X avrebbero "
               "colpito piu' spesso (gioco X+d). Poi applico gli stessi 4 spostamenti agli altri due tavoli, "
               "che non hanno partecipato alla scelta.\n")
    out.append("| Ottimizzato su | spostamenti scelti | resa in-sample | resa sugli altri due |")
    out.append("|---|---|---|---|")
    for n in NOMI:
        c = Counter(mosse(cronologica(n), 1))
        scelti = sorted(sorted(range(36), key=lambda d: -c[d])[:4])

        def met(storia, sc=scelti):
            x = storia[-1]
            return sorted({m36(x + d) for d in sc}) if x else None

        def resa(nomi):
            p = net = 0
            for k in nomi:
                g, v, a, pp, nn = backtest(met, cronologica(k))
                p += pp
                net += nn
            return net / p * 100
        altri = [k for k in NOMI if k != n]
        out.append(f"| {n} | {scelti} | {resa([n]):+.1f}% | {resa(altri):+.1f}% |")
    out.append("")


def sezione_montecarlo(out, prove=2000, seed=7):
    """Stessi metodi su permanenze finte, generate a caso (3 tavoli x 200 colpi)."""
    import random
    rnd = random.Random(seed)
    out.append("## 6. Controllo con permanenze casuali (Monte Carlo)\n")
    out.append(f"Genero {prove} volte tre tavoli finti da 200 colpi (roulette perfettamente casuale) "
               "e applico gli stessi metodi. Se la resa ottenuta sulle permanenze vere e' tra quelle "
               "che il puro caso produce spesso, non c'e' alcun segnale.\n")
    out.append("| Metodo | resa sulle permanenze vere | resa media sul caso | % prove casuali con resa >= reale |")
    out.append("|---|---|---|---|")
    for nome, m in METODI.items():
        reale_p = reale_n = 0
        for n in NOMI:
            _, _, _, p, net = backtest(m, cronologica(n))
            reale_p += p
            reale_n += net
        reale = reale_n / reale_p
        rese = []
        for _ in range(prove):
            P = N = 0
            for _t in range(3):
                seq = [rnd.randrange(37) for _ in range(200)]
                _, _, _, p, net = backtest(m, seq)
                P += p
                N += net
            rese.append(N / P if P else 0)
        media = sum(rese) / len(rese)
        quota = sum(r >= reale for r in rese) / len(rese) * 100
        out.append(f"| {nome} | {reale*100:+.1f}% | {media*100:+.1f}% | {quota:.0f}% |")
    out.append("")


def main():
    out = []
    sezione_mosse(out)
    sezione_distribuzioni(out)
    sezione_vertibili(out)
    sezione_metodi(out)
    sezione_ottimizzazione(out)
    sezione_montecarlo(out)
    print("\n".join(out))


if __name__ == "__main__":
    main()
