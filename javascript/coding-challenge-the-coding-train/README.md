# Coding Challenge di The Coding Train

Sfide del canale YouTube [The Coding Train](https://thecodingtrain.com/challenges), rifatte in JavaScript con [p5.js](https://p5js.org/) (ottobre 2023).
Per provarne una basta aprire il suo `index.html` nel browser: p5.js viene caricato da internet.

| Sfida | Stato | Da riprendere |
|---|---|---|
| `01_starfield` | quasi completa | Le scie non si vedono: in `show()` `pz` viene aggiornata prima di disegnare la linea, che così parte e finisce nello stesso punto |
| `02_menger_sponge_fractal` | completa | Ogni clic aggiunge un livello e moltiplica i cubi per 20: dopo 3 o 4 clic il browser rallenta molto |
| `03_snake` | appena iniziata | Il quadrato si muove, ma mancano cibo, coda e fine della partita. In `sketch.js` `LEFT_ARRO` va corretto in `LEFT_ARROW`; uscendo a sinistra o in alto il quadrato non rientra |
