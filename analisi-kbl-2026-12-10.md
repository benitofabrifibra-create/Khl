# KBL: Daegu KOGAS Pegasus – Wonju DB Promy, 10/12/2026

Mercato analizzato: **totale punti del 1° tempo, linea 85.5**.
Palla a due alle 19:00 KST (10:00 UTC) al Daegu Gymnasium. Arbitri: Kim Tae-hwan, Shin Hyung, Kim Su-yeon.

**Quando è stata fatta l'analisi:** la partita era già iniziata. Al momento della pick
(10:18 UTC) il 1° quarto era a 3:40 dalla fine, sul **15-12 per Daegu (27 punti)**.

## Fonte dei dati

API ufficiale della KBL (`api.kbl.or.kr`, la stessa usata da kbl.or.kr). Da lì ho preso:
- formazioni ufficiali e quintetti titolari;
- box score live e play-by-play;
- punteggi per quarto e statistiche avanzate (pace, ORtg, DRtg) di tutte le 90 partite
  di regular season 2026-27 giocate finora.

**VideoMind non è stato eseguito.** È un modello video-linguaggio basato su Qwen2-VL e
serve una GPU, mentre questo container ha solo 4 CPU e nessuna GPU. Inoltre la
diretta (tvN Sports / Naver) non è scaricabile da qui. Per un mercato sui punti il
play-by-play ufficiale è comunque più preciso della lettura dei fotogrammi.

## Formazioni ufficiali (dal feed KBL)

**Daegu KOGAS** (allenatore Kang Hyuk)
- Quintetto: Ra Gun-ah #20 (C), Kim Jun-il #31 (C), SJ Belangel #0, Kim Min-gyu #13, Lee Ju-young #6
- Panchina: Keve Aluma, Yang Woo-hyuk, Park Jun-young, Choi Seung-wook, Woo Dong-hyun, Jeon Hyun-woo, Woo Sang-hyun
- **Assente: Jeong Seong-woo** (16.7 min di media, specialista difensivo sugli esterni)

**Wonju DB** (allenatore Lee Kyu-sup)
- Quintetto: Ethan Alvano #17, Lee Yong-woo #7, Lee Yu-jin #6, Jeong Hyo-geun #12, Rayshaun Hammonds #22
- Panchina: Henry Ellenson (25.2 punti di media), Lee Jung-hyun, Choi Sung-won, Lee Yun-ki, Jo Eun-hu, Kim Bo-bae, Lee Chae-hyung
- **Assente: Kang Sang-jae** (fuori da 6 partite)

## Struttura delle due squadre (stagione 2026-27, non trend)

| | Pace (possessi/40') | ORtg | DRtg | Punti 1° tempo fatti / subiti |
|---|---|---|---|---|
| Wonju DB | **76.8 (1ª in lega)** | 110.7 | 110.8 | 44.1 / 44.4 |
| Daegu KOGAS | 72.4 (8ª) | 110.0 | **107.6 (3ª)** | 42.1 / 41.6 |
| Media lega | 73.6 | 111.6 | 111.6 | totale 1° tempo 86.8 |

- **DB** gioca al ritmo più alto della lega e cerca la transizione: 29.7 tiri da tre e
  18.4 liberi a partita, primo per liberi tentati.
- **Daegu** pressa a tutto campo e rende il gioco più lento. La sua difesa a metà
  campo è la terza migliore della lega.
- Lo scontro di stile spinge il ritmo verso l'alto: la pressione di Daegu e la
  transizione di DB alzano il numero di possessi. In questa partita il ritmo nel
  1° quarto era di circa 77.5 possessi per 40 minuti.

## Modello pre-partita

- Pace atteso: 76.8 × 72.4 / 73.6 = **75.5**
- Efficienza attesa, fattore campo incluso: Daegu circa 110.7, DB circa 105.2 punti per 100 possessi
- Totale atteso sui 40 minuti: circa 163. Nella KBL il 1° tempo vale il 51.6% dei punti,
  quindi il **1° tempo atteso è circa 84-85**.
- Prima della palla a due la linea 85.5 era quindi corretta: nessun vantaggio
  netto né per l'under né per l'over.

## Cosa è cambiato in campo (live, 1° quarto, 3:40 dalla fine)

- **27 punti in 6:20.** Al ritmo attuale si arriva a circa 90 punti nel tempo.
- **Daegu è già a 5 falli di squadra** a 4:10 dalla fine del 1° quarto. Nella KBL
  dal 5° fallo di squadra si va in lunetta: per il resto del quarto ogni fallo
  difensivo di Daegu vale due liberi per DB.
- Daegu ha già 3 palle rubate e 4 punti in contropiede, mentre DB ha 4 palle perse.
  Il pressing produce possessi rapidi.
- Al tiro da due l'efficienza è altissima (8/11 complessivo) e calerà. Al tiro da
  tre è bassa (2/7) e salirà. Le due cose si compensano.

Proiezione: restano 14:10 di gioco, circa 27 possessi per squadra a 1.06-1.10
punti per possesso, più circa un punto per il bonus falli. Fanno **circa 59-60 punti
ancora da segnare**, per un **totale proiettato del 1° tempo di circa 86-87**.

## Pick

**OVER 85.5 punti nel 1° tempo**, ma **solo se la linea live è ancora 85.5 o più bassa**.

Probabilità stimata: **circa 55%**. Non è una pick sicura. Se il bookmaker ha già
spostato la linea live a 88 o più, il vantaggio sparisce e la scelta giusta è non
giocare.

### Rischi
- Contro DB Daegu tiene la terza miglior difesa della lega. Se nel 2° quarto rallenta
  il ritmo con il doppio pivot Ra Gun-ah e Kim Jun-il, si scende sotto quota 86.
- Le seconde linee (Lee Chae-hyung, Yang Woo-hyuk) entrano tra fine 1° e inizio
  2° quarto: rendimento offensivo più basso.
- DB senza Kang Sang-jae ha segnato poco nelle ultime uscite.
