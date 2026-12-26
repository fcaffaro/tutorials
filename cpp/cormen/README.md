# Strutture dati dal Cormen

Strutture dati in C++ seguendo *Introduzione agli algoritmi e strutture dati* di Cormen e altri (settembre 2021). Per ora ci sono solo le liste. Ordinamenti e heap in Python sono in [../../python/cormen](../../python/cormen).

| File | Contenuto |
|---|---|
| `List.h` | `List`, classe astratta, e `LinkedList`: aggiunta in testa, inserimento, inversione, primo e ultimo elemento |
| `main.cpp` | Prove con interi e con una classe `Person` |

Si apre in CLion, oppure `cmake -B build` e `cmake --build build`.

## Corretto il 26/12/2026

`reverse()` perdeva il nodo sentinella, quindi la stampa saltava l'ultimo elemento, e non aggiornava `getTail()`.

## Da riprendere

- `insert()` non aggiorna `tail` e `numElements`: dopo un inserimento in fondo `getTail()` è sbagliato.
- `insert()` con indice 0 inserisce in posizione 1; su una lista vuota o oltre la fine mette l'elemento dopo la sentinella, dove non si vede.
- I nodi non vengono mai liberati: manca il distruttore.
