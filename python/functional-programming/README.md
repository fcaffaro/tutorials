# Programmazione funzionale in Python

`monads.ipynb`: funtori, endofuntori, monoidi e monadi spiegati con classi Python. Esempio di partenza: leggere campi opzionali da un JSON. Lo si riscrive con un funtore `Maybe`, misurando quanto costa rispetto alla versione con gli `if`, poi con una monade `Maybe` che concatena validazioni. Alla fine la monade diventa un decoratore per le funzioni che possono fallire.
