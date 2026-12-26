# Codeforces

Problemi di [Codeforces](https://codeforces.com) risolti in Python tra aprile e settembre 2021: 24 problemi facili dell'archivio e due gare. Ogni soluzione legge da `sys.stdin`, come vuole il giudice: `python 800/116A_Tram.py < input.txt`.

**Le soluzioni non sono state verificate con gli esempi ufficiali** quando sono state raccolte qui (dicembre 2026). Per riprenderle: incolla l'esempio del testo in un file e confronta l'uscita.

## `800/`: archivio, difficoltà 800

Il nome del file è il codice del problema: `116A_Tram.py` è <https://codeforces.com/problemset/problem/116/A>. Tutte si avviano. `4A_Watermelon.py`, `50A_Domino_piling.py` e `96A_Football.py` sono di aprile 2021 e usano `input()` invece di `sys.stdin`. Il file del problema 110A si chiamava per sbaglio `100A_…`: rinominato.

## Gare

Nella cartella originale le soluzioni delle due gare erano mescolate. Qui ognuna è sotto la sua gara, con il nome del problema.

| Gara | Problema | File | Stato |
|---|---|---|---|
| [Global Round 16](https://codeforces.com/contest/1566) (12 settembre 2021) | A [Median Maximization](https://codeforces.com/contest/1566/problem/A) | `global-round-16/A_median_maximization.py` | Completa |
| | B [MIN-MEX Cut](https://codeforces.com/contest/1566/problem/B) | `global-round-16/B_min_mex_cut.py` | Completa |
| | C [MAX-MEX Cut](https://codeforces.com/contest/1566/problem/C) | `global-round-16/C_max_mex_cut.py` | Completa |
| | D1 [Seating Arrangements (easy)](https://codeforces.com/contest/1566/problem/D1) | `global-round-16/D1_seating_arrangements.py` | **Incompleta:** si interrompe a `s +=`, non si avvia |
| [Round 743, Div. 2](https://codeforces.com/contest/1573) (18 settembre 2021) | A [Countdown](https://codeforces.com/contest/1573/problem/A) | `round-743-div2/A_countdown.py` | Completa |
| | B [Swaps](https://codeforces.com/contest/1573/problem/B) | `round-743-div2/B_swaps.py` | Completa |
| | C [Book](https://codeforces.com/contest/1573/problem/C) | `round-743-div2/C_book.py` | Completa; un primo tentativo è rimasto commentato in fondo |
| | D [Xor of 3](https://codeforces.com/contest/1573/problem/D) | `round-743-div2/D_xor_of_3.py` | Completa |
| | E [Paint](https://codeforces.com/contest/1573/problem/E) | `round-743-div2/E_paint.py` | **Appena iniziata:** il ciclo si interrompe e sotto c'è una copia di `D_xor_of_3.py`; non si avvia |

Il problema di `C_book.py` è dedotto dal codice (capitoli con prerequisiti), come quello di `E_paint.py` (che raggruppa i valori uguali consecutivi). In fondo a `C_book.py` c'era una formula di Notion incollata per sbaglio: è stata spostata in `notion-kit`. Un `E.py` della Global Round 16 leggeva solo la prima riga dell'input e non è stato tenuto.
