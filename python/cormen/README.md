# Algoritmi dal Cormen

Algoritmi in Python con NumPy seguendo *Introduzione agli algoritmi e strutture dati* di Cormen e altri (febbraio 2021). La versione in C++, con le liste, è in [../../cpp/cormen](../../cpp/cormen).

| File | Contenuto |
|---|---|
| `Sorting/sorting_algorithms.py` | Insertion sort, merge sort, heap sort, quicksort (anche con pivot casuale), counting sort, radix sort, bucket sort |
| `Sorting/array_utils.py` | Sottovettore di somma massima, prodotto di matrici ricorsivo e di Strassen, permutazioni casuali, ricerca casuale |
| `Sorting/Array.py` | Sottovettore di somma massima come metodo di una sottoclasse di `np.ndarray` |
| `DataStructures/heap.py` | Heap su `np.ndarray`, massimo o minimo o con confronto personalizzato, con ordinamento |
| `DataStructures/heap_2021_03.py` | Un'altra versione dello heap, di marzo 2021, non corretta né provata |
| `DynamicProgramming/` | Programmazione dinamica (aprile 2021): pila di scatole più alta, sottosequenza crescente più lunga. Non provati |

Si eseguono dalla cartella `cormen`, perché `sorting_algorithms.py` importa `DataStructures`:

```sh
uv run --no-project --with numpy python -m Sorting.sorting_algorithms
```

## Corretto il 26/12/2026

- `merge_sort`: il ciclo di unione saltava l'ultima posizione.
- `quicksort` con `partition_method='randomized'`: si bloccava, perché `__randomized_partition` non riceveva né passava `key_extractor`.
- `counting_sort`: restituiva l'array di partenza invece di quello ordinato.
- `Heap` e `heap_sort`: lo heap non veniva mai riempito, perché `__build_heap` non era chiamata. Ora la chiama il costruttore.
- `strassen_multiplication`: nei sette prodotti usava il prodotto elemento per elemento al posto della chiamata ricorsiva, quindi era giusta solo per matrici 2×2.
- `random_search`: restituiva la posizione nella lista dei candidati rimasti, non nell'array.
- `matrix_multiply_recursive` era definita due volte, identica: tolta la copia. Corretto anche il testo dei tempi stampati.

Ogni funzione è stata provata confrontando i risultati con quelli di Python e NumPy, anche su 200 casi casuali.

## Limiti rimasti

- I prodotti di matrici funzionano solo con matrici quadrate di lato potenza di 2, come nel libro.
- `bucket_sort` vuole numeri in [0, 1); `counting_sort` interi non negativi.
