# Tabella Eureka — decifrazione e verifica su 600 colpi reali

Dati: 3 permanenze da 200 colpi (Immersive Roulette, Roulette Evolution, gamblingcounting.com),
trascritte in `permanenze.py`. Codice riproducibile: `python3 tabella.py`, `python3 analisi.py --montecarlo`
(con `--inverti` si rifà tutto leggendo le permanenze nel verso opposto).

---

## 1. Come è costruita la tabella

**È un unico ciclo aritmetico.** Si parte da 3 e si somma sempre 11 (modulo 36, con 36 al posto di 0), riga dopo riga:

```
 3 14 25 | 36 11 22 | 33  8 19      (+11 → a capo)
30  5 16 | 27  2 13 | 24 35 10
21 32  7 | 18 29  4 | 15 26  1
12 23 34 |  9 20 31 |  6 17 28
```

Poiché 11 e 36 non hanno divisori comuni, il ciclo tocca tutti i numeri da 1 a 36 una sola volta.
I bordi ripetono la riga e la colonna opposte, quindi la tabella è un **toro**: si chiude su sé stessa.

Conseguenze dirette:

| Direzione | Passo |
|---|---|
| destra | +11 |
| giù | −9 (+27) |
| diagonale ↘ | +2 |
| diagonale ↗ | +20 |

## 2. Analogie trovate

1. **Le colonne sono le "figure" (radice digitale).** Ogni colonna contiene i 4 numeri con la stessa
   riduzione a una cifra: col.1 = figura 3 (3-12-21-30), col.2 = figura 5, col.3 = 7, col.4 = 9,
   col.5 = 2, col.6 = 4, col.7 = 6, col.8 = 8, col.9 = 1. Le figure avanzano di +2: 3-5-7-9-2-4-6-8-1.
2. **Colore = parità della figura.** Le figure pari (2, 4, 6, 8) sono tutte nere. Le figure dispari sono tutte rosse
   tranne **10 e 28**, le due sole anomalie della roulette. La "fascia rossa" della tua tabella (colonne 9-1-2-3-4)
   è proprio l'insieme delle figure dispari: per questo 10 e 28 risultano colorati di rosso pur essendo neri.
3. **Il blocco blu (figure 3, 5, 7) è composto solo da numeri rossi**: 12 su 12.
   Il verde ha 4 rossi, il rosa ne ha 2.
4. **I tre blocchi sono perfettamente bilanciati.** Ognuno ha:
   - somma **222** (666 / 3);
   - 4 numeri per dozzina e 4 per colonna del tappeto;
   - 6 pari / 6 dispari e 6 manque / 6 passe.
5. **Ogni riga** ha 3 numeri per dozzina e 3 per colonna del tappeto. Le somme delle righe valgono 171, 162, 153 e 180:
   sono tutti multipli di 9 e differiscono di 9.
6. **Ogni terzina** (riga dentro un blocco, es. 3-14-25) ha un numero per dozzina e uno per colonna del tappeto.
   Le sue somme ruotano su 42, 69, 60, 51.
7. **Ogni colonna della tabella cade per intero in una sola colonna del tappeto**:
   - figure 3, 6, 9 → colonna 3;
   - figure 2, 5, 8 → colonna 2;
   - figure 1, 4, 7 → colonna 1.
8. **Sul cilindro i blocchi non formano settori.** I numeri di ogni blocco sono sparsi lungo tutta la ruota,
   quindi la tabella non ha legami con la fisica del lancio.

In sintesi, la tabella è una **riorganizzazione molto elegante e simmetrica dei 36 numeri**, perché ricalca le
regolarità del tappeto (dozzine, colonne, colori). Proprio per questo, però, non contiene informazioni sull'ordine
in cui escono i numeri.

## 3. Le permanenze viste attraverso la tabella

| | Blu | Verde | Rosa | Zero |
|---|---|---|---|---|
| Immersive | 65 | 58 | 70 | 7 |
| Evolution | 53 | 63 | 81 | 3 |
| GamblingCounting | 62 | 64 | 70 | 4 |
| **Totale** | 180 | 185 | **221** | 14 |
| Atteso | 194.6 | 194.6 | 194.6 | 16.2 |

Test χ² sul totale: p = 0.14, cioè uno scarto compatibile con il caso.
Il rosa in eccesso viene quasi tutto da Evolution (81).

- **Figure**: la figura 1 (1-10-19-28, la tua colonna "anomala") è la più uscita, con 81 uscite contro 65 attese.
  È una curiosità e niente di più: considerando tutte e 9 le figure, p = 0.39.
- **Righe della tabella**: 156, 153, 131 e 146 uscite (p = 0.47). Distribuzione regolare.
- **Numeri pieni**: il più uscito è il 33 (25 volte), il meno uscito il 15 (9). Su 600 colpi p = 0.86, cioè
  una distribuzione perfettamente casuale.

**Il colpo successivo "rispetta" la tabella?**

| Relazione con il colpo precedente | Osservato | Atteso | z |
|---|---|---|---|
| stesso blocco | 35.0% | 32.4% | +1.3 |
| stessa figura | 12.2% | 10.8% | +1.1 |
| stessa riga | 23.3% | 24.3% | −0.6 |
| vicino sul toro 3×3 | 24.5% | 24.3% | +0.1 |
| stessa terzina | 7.7% | 8.1% | −0.3 |
| successore +11 | 3.1% | 2.7% | +0.6 |

Nessuno scarto si avvicina alla significatività (servirebbe |z| > 2, e anche di più visto il numero di test).

## 4. Metodi derivati dalla tabella e backtest

Ho trasformato la tabella in 14 regole di gioco concrete. Tutte puntano a numeri pieni con posta piatta
e pagamento 35:1, e ognuna decide la puntata guardando solo i colpi già usciti.

| Metodo (numeri giocati) | Giocate | Vinte | Attese | Saldo (unità) | ROI |
|---|---|---|---|---|---|
| Figura ritardataria (4) | 528 | 68 | 57.1 | +336 | **+15.9%** |
| Doppietta di blocco → rigioca il blocco (12) | 202 | 76 | 65.5 | +312 | +12.9% |
| Figura dell'ultimo numero (4) | 580 | 71 | 62.7 | +236 | +10.2% |
| Blocco dell'ultimo numero (12) | 580 | 204 | 188.1 | +384 | +5.5% |
| Figura successiva +2 (4) | 580 | 67 | 62.7 | +92 | +4.0% |
| Ciclo +11, 3 successivi (3) | 580 | 49 | 47.0 | +24 | +1.4% |
| Fascia figure pari/dispari (16/20) | 580 | 296 | 285.5 | +92 | +0.9% |
| Croce riga+colonna (12) | 580 | 194 | 188.1 | +24 | +0.3% |
| Blocco ritardatario (12) | 582 | 194 | 188.8 | 0 | 0.0% |
| Blocco più caldo negli ultimi 12 (12) | 564 | 186 | 182.9 | −72 | −1.1% |
| Vicini sul toro 3×3 (9) | 580 | 143 | 141.1 | −72 | −1.4% |
| Riga dell'ultimo numero (9) | 580 | 135 | 141.1 | −360 | −6.9% |
| Terzina dell'ultimo numero (3) | 580 | 45 | 47.0 | −120 | −6.9% |
| Doppietta di blocco → gioca gli altri 2 (24) | 202 | 124 | 131.0 | −384 | −7.9% |

Il risultato più interessante è la **figura ritardataria** (giocare i 4 numeri della colonna della tabella
che manca da più tempo). Chiude in attivo su tutte e tre le permanenze (+15.1%, +18.0%, +14.5%) e in entrambi
i versi di lettura (+18.4% invertendo l'ordine).

## 5. È un metodo vincente? La verifica onesta

1. **Test sul caso puro.** Ho generato 2.000 serie di 600 numeri realmente casuali e ci ho applicato gli stessi
   14 metodi. Nel **98.9%** dei casi almeno un metodo chiude in attivo, e il migliore ha un ROI mediano di
   **+12.1%**. In media 5 metodi su 14 risultano positivi **su numeri puramente casuali**.
2. **Probabilità di ottenere +15.9% per puro caso:**
   - circa **6%** per la sola figura ritardataria;
   - circa **32%** per il migliore dei 14 metodi, cioè la situazione reale, perché ho scelto il migliore *dopo*
     aver visto i dati.

   È un risultato del tutto ordinario.
3. **Scelta su una permanenza, prova sulle altre.** Spesso il metodo migliore crolla. Il "blocco dell'ultimo numero"
   fa +33.8% su Evolution e poi −10.5% e −7.2% sulle altre due. La "figura successiva" fa +25.3%, poi −34.0%.
4. **Il motivo di fondo.** Ogni metodo della tabella punta un insieme fisso di numeri. Qualunque insieme di k numeri
   esce con probabilità k/37 a ogni colpo, indipendentemente da cosa è uscito prima. Lo zero porta il valore
   atteso di **ogni** combinazione a **−2.70%** della posta. Ritardi, ripetizioni e vicinanze in tabella non cambiano
   questa probabilità, perché la pallina non ricorda i colpi precedenti.

## 6. Conclusione

- La Tabella Eureka è un oggetto matematico vero e ben costruito: un ciclo +11 su un toro 4×9, con colonne =
  figure, colore = parità della figura (eccezioni 10 e 28) e blocchi bilanciati con somma 222.
  Le analogie che hai intuito esistono, ma riguardano **come sono disposti i numeri sul tappeto**, non **quando escono**.
- Sulle 600 uscite reali nessuno scarto è statisticamente significativo.
- I metodi che risultano in attivo (figura ritardataria, doppietta di blocco) rientrano esattamente in ciò che
  il caso produce quando si provano molte regole sugli stessi dati.
- Per verificarlo davvero bisogna fissare **una** regola (per esempio la figura ritardataria), non cambiarla più e
  registrarla su **almeno 2.000-3.000 colpi nuovi**, senza denaro reale. Il risultato atteso è un ROI vicino a −2.7%.
