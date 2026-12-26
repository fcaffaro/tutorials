# Prove con pygame

Novembre 2022.

- `basics.py` e `utils.py`: finestra di base, caricamento di immagini e testo; `BoxGame.py` ci costruisce sopra un gioco minimo.
- `Starship Meteors.py`: gioco completo, con un'astronave mossa dalle frecce che deve schivare meteoriti sempre più veloci. Lo schema è quello del gioco omonimo del libro *A Beginners Guide to Python 3 Programming* di John Hunt.
- `Starship.py`: un abbozzo della sola astronave.

Le icone (`images/img.png` per l'astronave, `images/img_1.png` per il meteorite, più due versioni piccole) sono scaricate e la licenza non è nota, quindi restano solo sul computer (`.gitignore`). Senza di loro `Starship Meteors.py` si ferma al caricamento: basta mettere due PNG qualsiasi con quei nomi.

Si avvia dalla cartella `pygame` (pygame non si compila su Python 3.14):

```sh
uv run -p 3.12 --no-project --with pygame,numpy python "Starship Meteors.py"
```

Non rieseguito a dicembre 2026.
