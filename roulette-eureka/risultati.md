## 1. Spostamenti sulla tabella tra un colpo e il successivo

Per ogni coppia di uscite consecutive (zero escluso) calcolo lo spostamento d = (b - a) mod 36, cioe' che 'mossa' ha fatto la pallina sulla Tabella Eureka. Se la roulette e' casuale ogni d ha probabilita' 1/36.

### Distanza 1 colpo/i

| Mossa | Immersive oss/att | Evolution oss/att | Terzo tavolo oss/att | Totale oss/att | z |
|---|---|---|---|---|---|
| ripetizione (0) | 2/5.1 | 4/5.4 | 6/5.3 | 12/15.8 | -0.97 |
| verticale (+-9) | 8/10.3 | 17/10.7 | 13/10.6 | 38/31.6 | +1.17 |
| stessa colonna a 2 righe (18) | 6/5.1 | 8/5.4 | 7/5.3 | 21/15.8 | +1.33 |
| orizzontale (+-11) | 9/10.3 | 11/10.7 | 12/10.6 | 32/31.6 | +0.07 |
| diagonale \ (+-2) | 9/10.3 | 11/10.7 | 9/10.6 | 29/31.6 | -0.48 |
| diagonale / (+-20) = sostituzione | 11/10.3 | 11/10.7 | 10/10.6 | 32/31.6 | +0.07 |

Chi-quadro su tutti i 36 spostamenti: 31.0 (35 g.l.), p = 0.66. Spostamenti piu' frequenti: d=29 (22), d=35 (22), d=3 (21), d=18 (21), d=24 (20)

### Distanza 2 colpo/i

| Mossa | Immersive oss/att | Evolution oss/att | Terzo tavolo oss/att | Totale oss/att | z |
|---|---|---|---|---|---|
| ripetizione (0) | 6/5.1 | 11/5.4 | 4/5.3 | 21/15.8 | +1.33 |
| verticale (+-9) | 7/10.2 | 13/10.7 | 10/10.6 | 30/31.6 | -0.28 |
| stessa colonna a 2 righe (18) | 9/5.1 | 4/5.4 | 5/5.3 | 18/15.8 | +0.57 |
| orizzontale (+-11) | 14/10.2 | 10/10.7 | 16/10.6 | 40/31.6 | +1.55 |
| diagonale \ (+-2) | 8/10.2 | 9/10.7 | 15/10.6 | 32/31.6 | +0.08 |
| diagonale / (+-20) = sostituzione | 20/10.2 | 12/10.7 | 6/10.6 | 38/31.6 | +1.18 |

Chi-quadro su tutti i 36 spostamenti: 49.1 (35 g.l.), p = 0.06. Spostamenti piu' frequenti: d=16 (28), d=3 (23), d=6 (23), d=25 (23), d=15 (22)

### Distanza 3 colpo/i

| Mossa | Immersive oss/att | Evolution oss/att | Terzo tavolo oss/att | Totale oss/att | z |
|---|---|---|---|---|---|
| ripetizione (0) | 8/5.1 | 5/5.3 | 6/5.2 | 19/15.7 | +0.85 |
| verticale (+-9) | 14/10.3 | 8/10.6 | 12/10.5 | 34/31.4 | +0.48 |
| stessa colonna a 2 righe (18) | 7/5.1 | 6/5.3 | 7/5.2 | 20/15.7 | +1.10 |
| orizzontale (+-11) | 10/10.3 | 12/10.6 | 11/10.5 | 33/31.4 | +0.30 |
| diagonale \ (+-2) | 8/10.3 | 9/10.6 | 9/10.5 | 26/31.4 | -0.99 |
| diagonale / (+-20) = sostituzione | 6/10.3 | 14/10.6 | 9/10.5 | 29/31.4 | -0.44 |

Chi-quadro su tutti i 36 spostamenti: 29.9 (35 g.l.), p = 0.71. Spostamenti piu' frequenti: d=1 (24), d=3 (22), d=35 (22), d=18 (20), d=27 (20)

## 2. Distribuzione per figura (colonna Eureka), blocco e riga

### Figura/colonna

| Tavolo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | chi2 p |
|---|---|---|---|---|---|---|---|---|---|---|
| Immersive | 32 | 18 | 29 | 18 | 18 | 20 | 18 | 18 | 22 | 0.22 |
| Evolution | 25 | 26 | 13 | 19 | 19 | 24 | 21 | 32 | 18 | 0.19 |
| Terzo tavolo | 24 | 21 | 25 | 19 | 18 | 24 | 19 | 22 | 24 | 0.96 |

### Blocco

| Tavolo | blu | verde | rosa | chi2 p |
|---|---|---|---|---|
| Immersive | 65 | 58 | 70 | 0.57 |
| Evolution | 53 | 63 | 81 | 0.05 |
| Terzo tavolo | 62 | 64 | 70 | 0.77 |

### Riga tabella

| Tavolo | 1 | 2 | 3 | 4 | chi2 p |
|---|---|---|---|---|---|
| Immersive | 58 | 48 | 42 | 45 | 0.39 |
| Evolution | 58 | 53 | 41 | 45 | 0.31 |
| Terzo tavolo | 40 | 52 | 48 | 56 | 0.42 |

## 3. Vertibili, sostituzioni e ripetizioni nel colpo successivo

| Tavolo | coppie | b = vertibile(a) | b = a+-20 | b = a | atteso per singolo numero |
|---|---|---|---|---|---|
| Immersive | 192 | 4 | 11 (att 10.4) | 2 | 5.2 |
| Evolution | 196 | 6 | 11 (att 10.6) | 4 | 5.3 |
| Terzo tavolo | 195 | 6 | 10 (att 10.5) | 6 | 5.3 |

## 4. Backtest dei metodi ricavati dalla tabella

Puntata: 1 pezzo per numero, pagamento 35:1, un solo colpo per segnale, nessuna progressione. 'Netto' e' in pezzi. 'Atteso' = vincite che darebbe il puro caso.

### A. Croce Eureka (8 vicini)

_Dopo X: gioca gli 8 vicini di X sulla tabella (+-2, +-9, +-11, +-20)._

| Tavolo | giocate | vinte | attese | pezzi puntati | netto | resa | z |
|---|---|---|---|---|---|---|---|
| Immersive | 192 | 37 | 41.5 | 1536 | -204 | -13.3% | -0.79 |
| Evolution | 196 | 50 | 42.4 | 1568 | +232 | +14.8% | +1.32 |
| Terzo tavolo | 195 | 44 | 42.2 | 1560 | +24 | +1.5% | +0.32 |
| **Totale** | 583 | 131 | 126.1 | 4664 | +52 | +1.1% | +0.50 |

### B. Colonna/figura (4 numeri)

_Dopo X: gioca i 4 numeri della colonna Eureka di X (stessa figura)._

| Tavolo | giocate | vinte | attese | pezzi puntati | netto | resa | z |
|---|---|---|---|---|---|---|---|
| Immersive | 192 | 16 | 20.8 | 768 | -192 | -25.0% | -1.11 |
| Evolution | 196 | 29 | 21.2 | 784 | +260 | +33.2% | +1.80 |
| Terzo tavolo | 195 | 26 | 21.1 | 780 | +156 | +20.0% | +1.13 |
| **Totale** | 583 | 71 | 63.0 | 2332 | +224 | +9.6% | +1.06 |

### C. Ponte vertibile+sostituzioni (<=4)

_Dopo X: gioca X, il vertibile di X e i due sostituti +-20._

| Tavolo | giocate | vinte | attese | pezzi puntati | netto | resa | z |
|---|---|---|---|---|---|---|---|
| Immersive | 192 | 17 | 20.4 | 755 | -143 | -18.9% | -0.80 |
| Evolution | 196 | 21 | 20.6 | 762 | -6 | -0.8% | +0.09 |
| Terzo tavolo | 195 | 22 | 20.6 | 761 | +31 | +4.1% | +0.33 |
| **Totale** | 583 | 60 | 61.6 | 2278 | -118 | -5.2% | -0.21 |

### D. Vettore (prosecuzione, 9 numeri)

_Dopo a -> b: la pallina 'prosegue' sulla tabella con lo stesso vettore._

| Tavolo | giocate | vinte | attese | pezzi puntati | netto | resa | z |
|---|---|---|---|---|---|---|---|
| Immersive | 182 | 40 | 44.3 | 1638 | -198 | -12.1% | -0.74 |
| Evolution | 188 | 50 | 45.7 | 1692 | +108 | +6.4% | +0.73 |
| Terzo tavolo | 184 | 46 | 44.8 | 1656 | +0 | +0.0% | +0.21 |
| **Totale** | 554 | 136 | 134.8 | 4986 | -90 | -1.8% | +0.12 |

### E. Blocco ripetuto (12 numeri)

_Se gli ultimi due colpi cadono nello stesso blocco (blu/verde/rosa), gioca quel blocco (12 numeri)._

| Tavolo | giocate | vinte | attese | pezzi puntati | netto | resa | z |
|---|---|---|---|---|---|---|---|
| Immersive | 56 | 18 | 18.2 | 672 | -24 | -3.6% | -0.05 |
| Evolution | 86 | 37 | 27.9 | 1032 | +300 | +29.1% | +2.10 |
| Terzo tavolo | 60 | 21 | 19.5 | 720 | +36 | +5.0% | +0.42 |
| **Totale** | 202 | 76 | 65.5 | 2424 | +312 | +12.9% | +1.58 |

### F. Triangolo (vicini comuni)

_Se gli ultimi due numeri sono vicini sulla tabella, gioca le caselle vicine a entrambi (chiudono il triangolo)._

| Tavolo | giocate | vinte | attese | pezzi puntati | netto | resa | z |
|---|---|---|---|---|---|---|---|
| Immersive | 37 | 2 | 2.9 | 108 | -36 | -33.3% | -0.56 |
| Evolution | 50 | 6 | 4.2 | 156 | +60 | +38.5% | +0.91 |
| Terzo tavolo | 44 | 4 | 3.7 | 138 | +6 | +4.3% | +0.15 |
| **Totale** | 131 | 12 | 10.9 | 402 | +30 | +7.5% | +0.36 |

## 5. Prova anti-illusione: ottimizzo su un tavolo, verifico sugli altri

Per ciascun tavolo cerco i 4 spostamenti d (mod 36) che dopo un'uscita X avrebbero colpito piu' spesso (gioco X+d). Poi applico gli stessi 4 spostamenti agli altri due tavoli, che non hanno partecipato alla scelta.

| Ottimizzato su | spostamenti scelti | resa in-sample | resa sugli altri due |
|---|---|---|---|
| Immersive | [3, 12, 16, 24] | +59.4% | +3.6% |
| Evolution | [3, 7, 27, 31] | +88.3% | -16.3% |
| Terzo tavolo | [9, 26, 29, 35] | +84.6% | -2.6% |

## 6. Controllo con permanenze casuali (Monte Carlo)

Genero 2000 volte tre tavoli finti da 200 colpi (roulette perfettamente casuale) e applico gli stessi metodi. Se la resa ottenuta sulle permanenze vere e' tra quelle che il puro caso produce spesso, non c'e' alcun segnale.

| Metodo | resa sulle permanenze vere | resa media sul caso | % prove casuali con resa >= reale |
|---|---|---|---|
| A. Croce Eureka (8 vicini) | +1.1% | -2.5% | 32% |
| B. Colonna/figura (4 numeri) | +9.6% | -2.6% | 13% |
| C. Ponte vertibile+sostituzioni (<=4) | -5.2% | -2.7% | 58% |
| D. Vettore (prosecuzione, 9 numeri) | -1.8% | -2.6% | 45% |
| E. Blocco ripetuto (12 numeri) | +12.9% | -3.0% | 6% |
| F. Triangolo (vicini comuni) | +7.5% | -2.3% | 37% |

