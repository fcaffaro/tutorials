# Output strutturati da un LLM con instructor e pydantic

Esercizi (dicembre 2025) sugli esempi di [instructor](https://python.useinstructor.com/): risposte di un LLM validate da modelli pydantic.

- dati mancanti, con un modello "forse" (`MaybeUserDetail`)
- validazione con regole proprie (`model_validator`), anche con un passaggio di ragionamento prima della risposta
- pianificazione di query in più passi
- estrazione di un grafo di conoscenza, disegnato con Graphviz
- validazione con citazioni dal testo di partenza

Serve una chiave OpenAI nell'ambiente (`OPENAI_API_KEY`).
