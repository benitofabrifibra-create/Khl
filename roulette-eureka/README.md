# Tabella Eureka: decifrazione e prova su 600 colpi reali

Dati: tre storici da 200 colpi trascritti dagli screenshot: Immersive Roulette, Roulette Evolution e un terzo tavolo da gamblingcounting.com (`permanenze.py`).
Script: `eureka.py` (verifica della struttura), `analisi.py` (analogie e backtest). Le tabelle complete sono in `risultati.md`.

## 1. Come è costruita la tabella

La tabella non è casuale: è costruita con una sola regola aritmetica, e tutte le altre tabelle della foto ne sono conseguenze.

**Regola base: ogni casella è la precedente +11 (mod 36).**
Lette riga per riga, le 36 caselle formano un ciclo unico:
3 → 14 → 25 → 36 → 11 → 22 → 33 → 8 → 19 → 30 → 5 → … → 17 → 28 → (39−36 =) 3.
La griglia 4×9 è questo ciclo tagliato a righe di 9.

Da questa regola discendono tutte le direzioni:

| Direzione sulla tabella | Spostamento | Significato |
|---|---|---|
| destra / sinistra | ±11 | progressione base |
| giù / su | −9 / +9 | stessa **figura** (radice numerica) |
| diagonale ↘ / ↖ | +2 / −2 | numeri consecutivi dispari o pari (3,5,7,9,11…) |
| diagonale ↗ / ↙ | +20 / −20 | sono le tue **“sostituzioni ±20”** |

**Le colonne sono le figure del Lotto.** Ogni colonna contiene i 4 numeri con la stessa radice (n mod 9):
col1 = F3 (3,12,21,30), col2 = F5, col3 = F7, col4 = F9, col5 = F2, col6 = F4, col7 = F6, col8 = F8, col9 = F1.
L'ordine delle colonne è 3,5,7,9,2,4,6,8,1, cioè +2 di figura a ogni passo.

**I “vertibili” stanno quasi sempre nella stessa colonna.** Invertire le cifre cambia il numero di un multiplo di 9 (es. 12↔21: +9), e la riduzione mod 36 (41→5, 42→6, 43→7, 81→9, 82→10, 52→16, 53→17, 63→27, 72→36) non cambia la figura. Quindi 31 vertibili su 36 sono nella stessa colonna. Le uniche eccezioni sono i gemelli trattati alla maniera del Lotto: 11↔19, 22↔29, 33↔3.

**I tre blocchi colorati e il rosso/nero:**
- **Blu** (figure 3,5,7) = 12 numeri, **tutti rossi**.
- **Verde** (figure 9,2,4): rossi solo 9,18,27,36.
- **Rosa** (figure 6,8,1): rossi solo 1 e 19.

Ne segue una regola compatta: **rosso = figura dispari, tranne 10 e 28.** Nessun numero di figura pari è rosso.

**Rapporto con il tappeto:** ogni colonna della tabella sta dentro una colonna del tappeto (la figura determina n mod 3), e ogni blocco contiene una figura per ciascuna colonna del tappeto.

**Rapporto con il cilindro: quasi nessuno.** I vicini sulla tabella non sono vicini sulla ruota: la distanza media sul cilindro è 8,2 per ±2, 8,3 per ±11, 9,9 per ±9, contro 9,5 tra due numeri a caso. Fanno eccezione ±20 e +18, che tendono a cadere nella metà opposta del cilindro (12,0 e 13,6). La tabella è quindi pura aritmetica dei numeri, non geometria della ruota.

## 2. Analogie cercate nelle permanenze reali

Tutte le prove riguardano rapporti tra colpi (spostamento sulla tabella), non ritardi o frequenze nude.
Le relazioni sono simmetriche: leggere la griglia dal più vecchio al più recente o al contrario dà gli stessi conteggi.

**Spostamenti tra colpi consecutivi (583 coppie, zero escluso):**

| Mossa sulla tabella | osservate | attese dal caso | z |
|---|---|---|---|
| ripetizione | 12 | 15,8 | −0,97 |
| verticale ±9 (stessa figura) | 38 | 31,6 | +1,17 |
| stessa colonna a 2 righe (+18) | 21 | 15,8 | +1,33 |
| orizzontale ±11 | 32 | 31,6 | +0,07 |
| diagonale ±2 | 29 | 31,6 | −0,48 |
| diagonale ±20 (sostituzione) | 32 | 31,6 | +0,07 |

Chi-quadro sui 36 spostamenti: p = 0,66. A distanza di 2 colpi spicca un po' la sostituzione ±20 sul tavolo Immersive (20 contro 10,2), ma sugli altri due tavoli sparisce (12 e 6), e a distanza 3 nessuna mossa si stacca.

**Vertibile esatto al colpo successivo:** 4, 6 e 6 volte, contro le 5,2–5,3 attese, cioè nella norma.

**Unica anomalia reale: Evolution ha un eccesso di neri** (115 neri contro 82 rossi, z = −2,35). Per quanto visto sopra, questo si traduce in “poco blocco blu, molto blocco rosa” (53 contro 81). Il fenomeno è la stessa cosa vista con la tabella, non un'analogia nuova.

## 3. Metodi ricavati dalla tabella e backtest

Regole comuni: 1 pezzo per numero, pagamento 35:1, un colpo per segnale, nessuna progressione.

| Metodo | Regola | Giocate | Vinte / attese | Resa |
|---|---|---|---|---|
| A. Croce Eureka | dopo X gioca i suoi 8 vicini (±2, ±9, ±11, ±20) | 583 | 131 / 126,1 | +1,1% |
| B. Colonna/figura | dopo X gioca i 4 numeri della sua colonna | 583 | 71 / 63,0 | +9,6% |
| C. Ponte | dopo X gioca X, il vertibile e X±20 | 583 | 60 / 61,6 | −5,2% |
| D. Vettore | dopo a→b gioca il punto b+(b−a) e i suoi 8 vicini | 554 | 136 / 134,8 | −1,8% |
| E. Blocco ripetuto | se 2 colpi di fila sono nello stesso blocco, gioca quel blocco | 202 | 76 / 65,5 | +12,9% |
| F. Triangolo | se 2 colpi di fila sono vicini, gioca le caselle vicine a entrambi | 131 | 12 / 10,9 | +7,5% |

I risultati positivi vengono quasi tutti dal tavolo Evolution. Su Immersive gli stessi metodi perdono: B −25%, E −3,6%, A −13%.

### Controlli di onestà

1. **Monte Carlo:** ho applicato gli stessi metodi a 2000 serie finte di 3×200 colpi casuali. Il caso puro produce una resa pari o migliore di quella reale nel 13% delle prove per B, nel 6% per E e nel 32–58% per gli altri. Avendo provato 6 metodi, è normale che uno o due escano così bene per fortuna.
2. **Ottimizzare su un tavolo e verificare sugli altri:** scegliendo i 4 spostamenti migliori su un tavolo la resa sembra enorme (+59%, +88%, +85%). Applicati agli altri due tavoli diventano +3,6%, −16,3% e −2,6%: il vantaggio sparisce appena esci dai dati su cui l'hai cercato.
3. **Metodo E su Evolution:** vince quasi solo con il blocco rosa (17 su 38), cioè sfrutta l'eccesso di neri di quella sessione, non la struttura della tabella.

## 4. Conclusione

- **Decifrazione:** la Tabella Eureka è il ciclo +11 mod 36 disposto su 4×9. Le colonne sono le figure, le diagonali sono i passi ±2 e le sostituzioni ±20, e i vertibili sono spostamenti verticali. Il blocco blu coincide con 12 rossi, e in generale rosso = figura dispari tranne 10 e 28.
- **Metodo più coerente con la tabella:** il B (giocare la colonna/figura dell'ultimo numero). Ha dato +9,6% su 600 colpi, ma è un risultato che il caso produce una volta su otto, e sul primo tavolo ha perso il 25%.
- **Nessuna relazione della tabella predice il colpo successivo oltre il caso:** tutti gli scarti sono dentro |z| < 2 sul totale. Su 600 colpi ogni metodo ha valore atteso −2,7% (1/37 per pezzo puntato), come qualunque puntata alla roulette. La tabella è uno strumento valido per leggere e raggruppare i numeri, ma non dà un vantaggio sul banco.
