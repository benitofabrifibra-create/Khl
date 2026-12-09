"""Analisi delle permanenze con la Tabella Eureka + backtest dei metodi derivati."""
import math
import random
import sys
from collections import Counter

from permanenze import SEQUENZE
from tabella import (BLOCK_NAMES, RED, block, col, figura, numbers_in_block,
                     numbers_in_col, numbers_in_row, row, torus_neighbors, triplet)

N37 = 37


def chi2_pvalue(obs, exp_probs):
    """Chi quadro di bontà dell'adattamento (p-value con approssimazione Wilson-Hilferty)."""
    n = sum(obs)
    chi2 = sum((o - n * p) ** 2 / (n * p) for o, p in zip(obs, exp_probs))
    k = len(obs) - 1
    z = ((chi2 / k) ** (1 / 3) - (1 - 2 / (9 * k))) / math.sqrt(2 / (9 * k))
    p = 0.5 * math.erfc(z / math.sqrt(2))
    return chi2, k, p


def distribuzioni(seqs):
    allspins = [x for s in seqs.values() for x in s]
    print("=" * 70)
    print(f"DISTRIBUZIONI ({len(allspins)} colpi totali)")
    print("=" * 70)

    # Blocchi
    for name, s in list(seqs.items()) + [("TOTALE", allspins)]:
        c = Counter(block(x) for x in s)
        obs = [c[0], c[1], c[2], c[None]]
        chi2, k, p = chi2_pvalue(obs, [12 / 37, 12 / 37, 12 / 37, 1 / 37])
        print(f"Blocchi {name:17s} Blu={obs[0]:3d} Verde={obs[1]:3d} Rosa={obs[2]:3d} Zero={obs[3]:2d}"
              f"  atteso≈{len(s)*12/37:.1f}  chi2={chi2:.2f} p={p:.2f}")
    print()
    # Figure (colonne tabella)
    for name, s in list(seqs.items()) + [("TOTALE", allspins)]:
        c = Counter(figura(x) for x in s if x)
        obs = [c[f] for f in range(1, 10)]
        chi2, k, p = chi2_pvalue(obs, [1 / 9] * 9)
        print(f"Figure  {name:17s} " + " ".join(f"F{f}={c[f]:2d}" for f in range(1, 10)) +
              f"  chi2={chi2:.2f} p={p:.2f}")
    print()
    # Righe tabella
    for name, s in list(seqs.items()) + [("TOTALE", allspins)]:
        c = Counter(row(x) for x in s if x)
        obs = [c[r] for r in range(4)]
        chi2, k, p = chi2_pvalue(obs, [1 / 4] * 4)
        print(f"Righe   {name:17s} " + " ".join(f"R{r+1}={c[r]:3d}" for r in range(4)) +
              f"  chi2={chi2:.2f} p={p:.2f}")
    print()
    # Numeri pieni
    c = Counter(allspins)
    obs = [c[n] for n in range(37)]
    chi2, k, p = chi2_pvalue(obs, [1 / 37] * 37)
    top = c.most_common(6)
    bottom = sorted(((c[n], n) for n in range(37)))[:6]
    print(f"Numeri pieni (600 colpi): atteso {600/37:.1f} a numero; chi2={chi2:.1f} (gdl {k}) p={p:.2f}")
    print("  più usciti :", ", ".join(f"{n}({k})" for n, k in top))
    print("  meno usciti:", ", ".join(f"{n}({k})" for k, n in bottom))


def transizioni(seqs, label):
    """Quanto spesso il colpo successivo è 'collegato' al precedente secondo la tabella."""
    rel = {
        "stesso blocco": lambda a, b: block(a) == block(b),
        "stessa figura (colonna)": lambda a, b: figura(a) == figura(b),
        "stessa riga": lambda a, b: row(a) == row(b),
        "vicino sul toro (3x3)": lambda a, b: b in torus_neighbors(a),
        "stessa terzina": lambda a, b: b in triplet(a),
        "successore +11 (ciclo)": lambda a, b: (b - a) % 36 == 11,
        "colonna successiva (fig.+2)": lambda a, b: col(b) == (col(a) + 1) % 9,
    }
    size = {"stesso blocco": 12, "stessa figura (colonna)": 4, "stessa riga": 9,
            "vicino sul toro (3x3)": 9, "stessa terzina": 3, "successore +11 (ciclo)": 1,
            "colonna successiva (fig.+2)": 4}
    print("=" * 70)
    print(f"TRANSIZIONI colpo -> colpo successivo ({label})")
    print("=" * 70)
    print(f"{'relazione':30s} {'casi':>5s} {'oss.':>5s} {'att.':>6s} {'%oss':>6s} {'%att':>6s} {'z':>6s}")
    for rname, f in rel.items():
        n = hits = 0
        for s in seqs.values():
            for a, b in zip(s, s[1:]):
                if a == 0:
                    continue
                n += 1
                if b != 0 and f(a, b):
                    hits += 1
        p = size[rname] / 37
        exp = n * p
        z = (hits - exp) / math.sqrt(n * p * (1 - p))
        print(f"{rname:30s} {n:5d} {hits:5d} {exp:6.1f} {100*hits/n:5.1f}% {100*p:5.1f}% {z:6.2f}")


# ---------------------------------------------------------------- metodi
def m_blocco_ultimo(hist):
    return numbers_in_block(block(hist[-1])) if hist[-1] else None


def m_blocco_ritardatario(hist):
    last_seen = {}
    for i, x in enumerate(hist):
        if x:
            last_seen[block(x)] = i
    if len(last_seen) < 3:
        return None
    b = min(range(3), key=lambda k: last_seen[k])
    return numbers_in_block(b)


def m_blocco_caldo(hist, w=12):
    if len(hist) < w:
        return None
    c = Counter(block(x) for x in hist[-w:] if x)
    b = max(range(3), key=lambda k: (c[k], -k))
    return numbers_in_block(b)


def m_blocco_dopo_doppietta(hist):
    a, b = hist[-2:] if len(hist) >= 2 else (0, 0)
    if a and b and block(a) == block(b):
        return numbers_in_block(block(b))
    return None


def m_blocco_contro_doppietta(hist):
    """Dopo due uscite nello stesso blocco, gioca gli altri due blocchi? -> 24 numeri."""
    a, b = hist[-2:] if len(hist) >= 2 else (0, 0)
    if a and b and block(a) == block(b):
        return [n for k in range(3) if k != block(b) for n in numbers_in_block(k)]
    return None


def m_figura_ultima(hist):
    return numbers_in_col(col(hist[-1])) if hist[-1] else None


def m_figura_successiva(hist):
    return numbers_in_col((col(hist[-1]) + 1) % 9) if hist[-1] else None


def m_figura_ritardataria(hist):
    last_seen = {}
    for i, x in enumerate(hist):
        if x:
            last_seen[col(x)] = i
    if len(last_seen) < 9:
        return None
    c = min(range(9), key=lambda k: last_seen[k])
    return numbers_in_col(c)


def m_riga_ultima(hist):
    return numbers_in_row(row(hist[-1])) if hist[-1] else None


def m_toro_3x3(hist):
    return torus_neighbors(hist[-1]) if hist[-1] else None


def m_croce(hist):
    """Riga + colonna dell'ultimo numero (12 numeri)."""
    if not hist[-1]:
        return None
    return sorted(set(numbers_in_row(row(hist[-1]))) | set(numbers_in_col(col(hist[-1]))))


def m_terzina(hist):
    return triplet(hist[-1]) if hist[-1] else None


def m_ciclo_11(hist):
    """I 3 numeri che seguono l'ultimo nel ciclo +11."""
    if not hist[-1]:
        return None
    return [((hist[-1] + 11 * k) - 1) % 36 + 1 for k in (1, 2, 3)]


def m_rosso_tabella(hist):
    """Se l'ultimo è nella 'fascia rossa' della tabella (figure dispari), rigioca la fascia (20 numeri)."""
    x = hist[-1]
    if not x:
        return None
    fascia = [n for n in range(1, 37) if figura(n) % 2 == 1]
    return fascia if x in fascia else [n for n in range(1, 37) if n not in fascia]


METODI = {
    "Blocco dell'ultimo numero (12)": m_blocco_ultimo,
    "Blocco ritardatario (12)": m_blocco_ritardatario,
    "Blocco più caldo ult.12 (12)": m_blocco_caldo,
    "Doppietta blocco -> stesso (12)": m_blocco_dopo_doppietta,
    "Doppietta blocco -> altri 2 (24)": m_blocco_contro_doppietta,
    "Figura dell'ultimo (4)": m_figura_ultima,
    "Figura successiva +2 (4)": m_figura_successiva,
    "Figura ritardataria (4)": m_figura_ritardataria,
    "Riga dell'ultimo (9)": m_riga_ultima,
    "Vicini sul toro 3x3 (9)": m_toro_3x3,
    "Croce riga+colonna (12)": m_croce,
    "Terzina dell'ultimo (3)": m_terzina,
    "Ciclo +11: 3 successivi (3)": m_ciclo_11,
    "Fascia figure pari/dispari (16/20)": m_rosso_tabella,
}


def backtest(seq, metodo):
    """Puntata piatta: 1 unità su ciascun numero pieno indicato (vincita 35:1)."""
    bets = hits = 0
    staked = 0
    expected_hits = 0.0
    net = 0
    for i in range(2, len(seq)):
        sel = metodo(seq[:i])
        if not sel:
            continue
        sel = set(sel)
        bets += 1
        staked += len(sel)
        expected_hits += len(sel) / N37
        if seq[i] in sel:
            hits += 1
            net += 36 - len(sel)
        else:
            net -= len(sel)
    return bets, hits, expected_hits, staked, net


def stampa_backtest(seqs, label):
    print("=" * 70)
    print(f"BACKTEST METODI ({label}) - puntata piatta sui numeri pieni, pagamento 35:1")
    print("=" * 70)
    print(f"{'metodo':36s} {'giocate':>7s} {'vinte':>6s} {'attese':>7s} {'saldo':>7s} {'ROI':>7s} {'z':>6s}")
    risultati = {}
    for mname, m in METODI.items():
        tot = [0, 0, 0.0, 0, 0]
        var = 0.0
        per_seq = {}
        for sname, s in seqs.items():
            r = backtest(s, m)
            per_seq[sname] = r
            for j in range(5):
                tot[j] += r[j]
        bets, hits, eh, staked, net = tot
        p = eh / bets if bets else 0
        z = (hits - eh) / math.sqrt(bets * p * (1 - p)) if bets else 0
        roi = net / staked if staked else 0
        risultati[mname] = (tot, per_seq)
        print(f"{mname:36s} {bets:7d} {hits:6d} {eh:7.1f} {net:+7d} {100*roi:+6.1f}% {z:+6.2f}")
    return risultati


def train_test(seqs):
    print("=" * 70)
    print("VERIFICA ONESTA: scelgo il metodo migliore su UNA sequenza e lo provo sulle altre due")
    print("=" * 70)
    names = list(seqs)
    for train in names:
        best = max(METODI, key=lambda m: backtest(seqs[train], METODI[m])[4] /
                   max(1, backtest(seqs[train], METODI[m])[3]))
        b = backtest(seqs[train], METODI[best])
        print(f"Migliore su {train}: '{best}'  ROI={100*b[4]/b[3]:+.1f}%")
        for test in names:
            if test == train:
                continue
            t = backtest(seqs[test], METODI[best])
            print(f"     -> su {test:17s}: ROI={100*t[4]/t[3]:+.1f}%  (vinte {t[1]} su {t[0]}, attese {t[2]:.1f})")


def montecarlo(n_sim=2000, seed=7):
    """Con numeri CASUALI veri, quanto spesso il 'metodo migliore' su 600 colpi sembra vincente?"""
    rng = random.Random(seed)
    best_rois = []
    pos_count = Counter()
    for _ in range(n_sim):
        seqs = {k: [rng.randrange(37) for _ in range(200)] for k in range(3)}
        rois = {}
        for mname, m in METODI.items():
            st = ne = 0
            for s in seqs.values():
                r = backtest(s, m)
                st += r[3]
                ne += r[4]
            rois[mname] = ne / st
        best = max(rois.values())
        best_rois.append(best)
        pos_count[sum(v > 0 for v in rois.values())] += 1
    best_rois.sort()
    frac_pos = sum(b > 0 for b in best_rois) / n_sim
    print("=" * 70)
    print(f"MONTE CARLO: {n_sim} simulazioni di 3x200 colpi PURAMENTE CASUALI, stessi {len(METODI)} metodi")
    print("=" * 70)
    print(f"Simulazioni in cui ALMENO un metodo chiude in attivo: {100*frac_pos:.1f}%")
    print(f"ROI del metodo migliore - mediana: {100*best_rois[n_sim//2]:+.1f}%, "
          f"90° percentile: {100*best_rois[int(n_sim*0.9)]:+.1f}%")
    media = sum(k * v for k, v in pos_count.items()) / n_sim
    print(f"Numero medio di metodi in attivo per simulazione: {media:.1f} su {len(METODI)}")


if __name__ == "__main__":
    reverse = "--inverti" in sys.argv
    seqs = {k: (v[::-1] if reverse else v) for k, v in SEQUENZE.items()}
    label = "ordine invertito" if reverse else "più recente in alto a sinistra"
    distribuzioni(seqs)
    print()
    transizioni(seqs, label)
    print()
    stampa_backtest(seqs, label)
    print()
    train_test(seqs)
    if "--montecarlo" in sys.argv:
        print()
        montecarlo()
