# PyTorch, tutorial di sentdex

Esercizi del 2020 dalla serie [Deep Learning with PyTorch](https://pythonprogramming.net/introduction-deep-learning-neural-network-pytorch/) di sentdex.

| File | Contenuto |
|---|---|
| `mnist.py` | Rete a strati completamente connessi su MNIST, che si scarica da sola |
| `appunti.md` | Appunti in inglese presi durante la serie: perché mescolare e bilanciare i dati, classe della rete e del dataset, come valutare il modello |
| `dog_cat_classifier.py` | Rete convoluzionale su immagini 50×50 in bianco e nero di cani e gatti, con registro dell'addestramento in `model.log` |

`dog_cat_classifier.py` vuole le foto in `PetImages/Cat` e `PetImages/Dog`, dal dataset [Microsoft Cats vs Dogs](https://www.microsoft.com/en-us/download/details.aspx?id=54765). La prima volta va messo `REBUILD_DATA = True`, per creare `training_data.npy`.

Non rieseguiti quando sono stati raccolti qui (dicembre 2026). In `dog_cat_classifier.py` `weight_decay=0.9` è molto alto e quasi certamente frena l'apprendimento.

Dello stesso autore c'è anche la serie [Python plays GTA V](https://pythonprogramming.net/game-frames-open-cv-python-plays-gta-v/), di cui era stata fatta solo la prima lezione.
