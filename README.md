# Tutorial

Appunti, esercizi e prove fatti seguendo tutorial e corsi, una cartella per argomento. Gli argomenti con più tutorial, come `machine-learning`, hanno una sottocartella per ciascuno.

## Indice

| Argomento | Contenuto | Fonte | Periodo | Stato |
|---|---|---|---|---|
| [folium](folium/folium.ipynb) | Mappe interattive in Python: marker, GeoJSON, mappe coropletiche, mappe di calore e cursore temporale | In gran parte esempi della [documentazione di Folium](https://python-visualization.github.io/folium/) | febbraio 2023 | Non rieseguito di recente: alcune mappe di sfondo e dati di esempio potrebbero non essere più disponibili |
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
