# Serie storiche con Prophet

`prophet_airline_passengers.ipynb` (ottobre 2025): la guida rapida di [Prophet](https://facebook.github.io/prophet/docs/quick_start.html#python-api) rifatta sui passeggeri aerei mensili (1949-1960). Si allena il modello, si prevedono i 12 mesi successivi e si disegnano previsione e componenti (trend e stagionalità annuale). I dati vengono scaricati da GitHub all'avvio.

Nota: `pystan` a volte va installato a parte. Con dati mensili il futuro va creato con `freq='ME'`.
