# Tutorial

Appunti, esercizi e prove fatti seguendo tutorial e corsi, una cartella per argomento. Gli argomenti con più tutorial, come `machine-learning`, hanno una sottocartella per ciascuno. `machine-learning` raccoglie i metodi classici, `deep-learning` le reti neurali.

## Indice

| Argomento | Contenuto | Fonte | Periodo | Stato |
|---|---|---|---|---|
| [cpp / basi](cpp/basi) | Stringhe, file, eccezioni, puntatori, classi ed ereditarietà, template: un solo programma con le prove commentate | Appunti ed esercizi personali | settembre 2021 | Compilato ed eseguito il 26/12/2026 |
| [cpp / cormen](cpp/cormen) | Lista collegata scritta da zero | Dal libro di algoritmi di Cormen | settembre 2021 | Da continuare: ci sono solo le liste. Corretta `reverse()` e rieseguito il 26/12/2026; altri errori noti nel suo README |
| [python / cormen](python/cormen) | Ordinamenti, heap, sottovettore massimo, prodotto di Strassen e algoritmi casuali, con NumPy | Dal libro di algoritmi di Cormen | febbraio 2021 | Corretti sette errori e provato il 26/12/2026; limiti nel suo README |
| [python / codeforces](python/codeforces) | 24 problemi facili dell'archivio e due gare (Global Round 16, Round 743) | Problemi di [Codeforces](https://codeforces.com), soluzioni personali | aprile-settembre 2021 | Non verificate con gli esempi ufficiali; due soluzioni di gara incomplete (vedi il suo README) |
| [python / pandas-premier-league](python/pandas-premier-league) | Pulizia e unione di tabelle prese dal web (Premier League 2019-20), coordinate parallele | Esperimento personale | settembre 2020 | Lo scraping non è stato rieseguito: le pagine sono cambiate (vedi il suo README) |
| [python / general](python/general) | Appunti sul linguaggio: collections, itertools, logging e altro (`python_various.ipynb`), file e percorsi, comandi utili di Jupyter, programmazione reattiva con RxPY; prove su walrus, quine e `multiprocessing.Pool` | Appunti personali, da documentazione e articoli | aprile - ottobre 2021 | Non rieseguito |
| [python / pygame](python/pygame) | Finestra di base, un gioco minimo e *Starship Meteors* (astronave che schiva meteoriti) | Dal libro *A Beginners Guide to Python 3 Programming* di John Hunt | novembre 2022 | Non rieseguito; le icone restano solo in locale |
| [python / testing](python/testing) | Prima prova di pytest: una fixture su una classe contatore | Esercizio personale | novembre 2022 | Il test passa (dicembre 2026) |
| [python / web-scraping](python/web-scraping) | BeautifulSoup e Selenium: funzioni dalla documentazione di Python, dati dei film Disney da Wikipedia | Appunti da un tutorial | luglio 2021 | Non rieseguito; `dataset_creation.ipynb` è salvato senza risultati (erano pagine HTML stampate). Selenium vuole un chromedriver, non incluso |
| [python / dash](python/dash) | Prima app con Dash e Plotly sui dati delle colonie di api | Dal tutorial [Dash by Plotly](https://github.com/Coding-with-Adam/Dash-by-Plotly) di Charming Data | aprile 2021 | Non rieseguito: usa `dash_core_components` e `dash_html_components`, oggi dentro `dash` |
| [python / graphics](python/graphics) | Frattali con `turtle`: albero frattale e altri | Esperimento personale | settembre 2021 | Non rieseguito |
| [javascript / p5js / snake](javascript/p5js/snake) | Snake con p5.js; il serpente rientra dal lato opposto | Coding Challenge di [The Coding Train](https://thecodingtrain.com) | novembre 2018 | Si apre nel browser |
| [nlp](nlp) | Espressioni regolari con `re`; il libro di NLTK (concordanze, collocazioni, frequenze) | Appunti da [Natural Language Processing with Python](https://www.nltk.org/book/) | luglio - ottobre 2021 | Non rieseguito: servono i dati di NLTK (`nltk.download`) |
| [computer-vision / opencv](computer-vision/opencv) | Rilevamento dei volti con le cascate di Haar | Esperimento personale, come i primi progetti del 2019 | luglio 2021 | Non rieseguito: vuole `haarcascade_frontalface_alt2.xml` (dal [repo di OpenCV](https://github.com/opencv/opencv/tree/master/data/haarcascades)) in `Untitled Folder/` e una foto in `images/` |
| [unreal-engine](unreal-engine) | Livelli di un tutorial di Unreal Engine 4.18 con i blueprint: baita nel bosco, paesaggio, foglie, acqua. Solo descrizione e anteprima | Tutorial non identificato | marzo - aprile 2018 | Gli asset binari sono in `_archivio/unreal-tutorial-2018.zip`, solo in locale |
| [folium](folium/folium.ipynb) | Mappe interattive in Python: marker, GeoJSON, mappe coropletiche, mappe di calore e cursore temporale | In gran parte esempi della [documentazione di Folium](https://python-visualization.github.io/folium/) | febbraio 2023 | Non rieseguito di recente: alcune mappe di sfondo e dati di esempio potrebbero non essere più disponibili |
| [deep-learning / transformers / positional encoding](deep-learning/transformers/positional-encoding/positional-encoding.ipynb) | Posizioni assolute: quanto peggiora BERT se la stessa frase inizia più avanti, e perché con RoBERTa l'esperimento va fatto in altro modo | Esperimento personale | maggio 2023 | Riscritto ed eseguito il 26/12/2026 (torch, transformers, datasets, scikit-learn, matplotlib) |
| [deep-learning / transformers / attention](deep-learning/transformers/attention/attention.ipynb) | Meccanismo di attenzione e architettura del Transformer: teoria e inizio di una classe `SelfAttention` | Appunti dall'articolo [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | dicembre 2022 | Da finire: `forward` si interrompe a metà riga; in `__init__` vanno corretti `emebed_size` → `embed_size` e `head_size_size` → `head_size` |
| [deep-learning / pytorch / freeCodeCamp](deep-learning/pytorch/freecodecamp) | Cinque moduli: tensori e gradienti, regressione lineare e logistica, reti con uno strato nascosto, CNN, ResNet; `LinearRegressionPyTorch.py` (dicembre 2020) riscrive la regressione del modulo 1 come classe; `util.py` (dicembre 2020) sposta i dati sulla GPU con un caricatore che lavora in parallelo | Appunti dal corso «PyTorch: Zero to GANs» di Jovian / freeCodeCamp, con parti di testo e codice del corso | febbraio 2023 | Non rieseguito: i dati (MNIST, CIFAR-10) vanno scaricati. I notebook originali del corso sono su [Jovian](https://jovian.com/aakashns). |
| [deep-learning / pytorch / sentdex](deep-learning/pytorch/sentdex) | Rete su MNIST e classificatore di cani e gatti, con appunti | Serie di tutorial di sentdex | novembre 2020 | Non rieseguito: le foto di cani e gatti vanno scaricate |
| [deep-learning / tensorflow](deep-learning/tensorflow) | `cnn_intro.ipynb`: CNN con Keras su FashionMNIST e CIFAR-10, con TensorBoard; `bayesian_cnn.ipynb`: CNN bayesiana in TensorFlow 1 su MNIST, con l'incertezza delle previsioni su EMNIST e su un dataset biologico, a confronto con una rete normale; `gan-schema.md`: schema di una DCGAN | Probabilmente esercitazioni di un corso, su Google Colab | febbraio 2021 | Non rieseguiti; il dataset biologico non c'è |
| [python / pandas-optimization](python/pandas-optimization/pandas_optimization.ipynb) | Velocità di pandas: indici, ricerche singole con `.at[]`, unioni, misurate con `%%timeit` | Appunti personali | novembre 2020 | Non rieseguito: `comparison.csv` non c'è più |
| [deep-learning / pytorch / lstm](deep-learning/pytorch/lstm) | LSTM a due celle che impara a continuare una sinusoide (marzo 2021); appunti sulle forme dei tensori di `nn.LSTM` e sull'etichettatura delle parti del discorso (`lstm_tutorial_pytorch.ipynb`, settembre 2022) | Riprendono l'esempio `time_sequence_prediction` di [pytorch/examples](https://github.com/pytorch/examples) e il tutorial [Sequence Models and LSTM](https://pytorch.org/tutorials/beginner/nlp/sequence_models_tutorial.html) | 2021 - 2022 | Non rieseguito |
| [deep-learning / pytorch / documentazione](deep-learning/pytorch/documentazione) | Avvio rapido, tensori, dataset e dataloader, trasformazioni, costruzione di un modello, autograd | Appunti dai [tutorial di PyTorch](https://docs.pytorch.org/tutorials/beginner/basics/intro.html), con parti di testo e codice originali | febbraio 2023 | Non rieseguito: FashionMNIST va scaricato |
| [javascript / coding challenge di The Coding Train](javascript/coding-challenge-the-coding-train) | Animazioni con p5.js: campo di stelle, spugna di Menger, Snake | Sfide del canale [The Coding Train](https://thecodingtrain.com/challenges) | ottobre 2023 | Da riprendere: Snake è appena iniziato, gli altri quasi completi. Non rieseguito |
| [python / logging](python/logging) | Modulo `logging`: livelli e formato, filtri, handler, configurazione da YAML | Appunti personali, dalla [documentazione di Python](https://docs.python.org/3/library/logging.html) | dicembre 2023 | Rieseguito il 26/12/2026 (serve PyYAML solo per `log_with_config.py`). Corretti `handlers.py`, che non partiva, e alcuni commenti |
| [machine-learning / kernel density estimation](machine-learning/kernel-density-estimation/kernel-density-estimation.ipynb) | Stima di densità con kernel gaussiano: teoria, versione scritta da zero e confronto con Scikit-learn | Appunti personali | marzo 2024 | Rieseguito il 26/12/2026 (numpy, matplotlib, scikit-learn). Corretta la normalizzazione del kernel: la curva originale non aveva area 1 |

## Corsi in repo separati

| Corso | Repo |
|---|---|
| Stanford CS224W, reti a grafo | [cs224W_GraphNeuralNetwork](https://github.com/fcaffaro/cs224W_GraphNeuralNetwork) |

## Regole

- Si tiene ciò che contiene appunti, esercizi o modifiche personali. Per il materiale solo scaricato basta il link nell'indice.
- Niente dataset, modelli, dipendenze installate o credenziali. I notebook si salvano senza output.
- Ogni cartella è indipendente e dichiara le proprie dipendenze solo se servono.
- I corsi grandi restano in un repo a parte, collegato qui sopra.
- Il codice riutilizzabile va nel repo `utilities`.
- A ogni aggiunta si aggiorna l'indice.
