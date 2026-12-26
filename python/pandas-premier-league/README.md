# Pandas e Premier League

Prova personale di pandas (settembre 2020): tabelle prese dal web, pulite e unite, poi disegnate.

| File | Contenuto |
|---|---|
| `clean_tools.py` | Funzioni per pulire una tabella (intestazioni, indici, righe e colonne da togliere, colonne vuote) da concatenare con `clean_df(df, funzione=argomento, …)`, e `fuzzy_merge` per unire due tabelle con nomi scritti in modo diverso (fuzzywuzzy) |
| `football_analysis_pandas.py` | Classifica 2019-20 da Wikipedia, statistiche da soccerstats e valori di mercato da Transfermarkt, unite per nome della squadra |
| `plot_tools.py` | Grafico a coordinate parallele (sulla classifica e su Iris) e l'inizio di una curva di Peano-Hilbert, mai finita |

## Stato (dicembre 2026)

- `clean_tools.py` si importa (serve `fuzzywuzzy`, oggi rinominato `thefuzz`).
- Lo scraping non è stato rieseguito: le pagine sono cambiate di sicuro, quindi gli indici delle tabelle (`[4]`, `[10]`, `[3]`) e i nomi delle colonne vanno ricontrollati. `football_analysis_pandas.py` si ferma comunque a metà, dopo la conversione dei valori di mercato.
- In `plot_tools.py`, `peano_hilbert` e `draw` sono incompleti (`set_pixel` non esiste). Le curve sono poi state riprese nel repo `math` (`space-filling-curves`).
