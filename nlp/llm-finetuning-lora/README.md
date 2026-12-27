# Fine-tuning di un LLM con LoRA e QLoRA

Esperimenti di dicembre 2025 su `Qwen/Qwen2.5-3B-Instruct`, con Hugging Face `transformers`, `peft` e `trl`. Tutto è in `lora_finetuning.ipynb`.

1. **LoRA di base**: tokenizzazione, `LoraConfig`, gradient checkpointing e `Trainer` su `dataset.json`, poche coppie domanda-risposta generiche in inglese.
2. **QLoRA su un personaggio**: modello quantizzato a 4 bit (`BitsAndBytesConfig`) e adapter LoRA allenati con `SFTTrainer` per far parlare il modello come Mariottide, il "cantante della tristezza" della serie di Maccio Capatonda. Il dataset sono 18 battute scritte a mano, in formato chat. Segue l'inferenza con l'adapter.
3. **Voce del personaggio**: sintesi della risposta con la voce clonata da un breve clip di riferimento, provata con F5-TTS (checkpoint italiano), StyleTTS2 e XTTS (Coqui). `convert_audio.py` converte il clip da `.m4a` a `.wav`.

## File
- `dataset.json`: dati della prova LoRA di base (`prompt`, `completion`)
- `mariottide_dataset.csv`: le battute di Mariottide, testo originale
- `mariottide_dataset.jsonl`: le stesse battute in formato chat, quello usato per l'allenamento
- `convert_audio.py`: conversione `.m4a` → `.wav` con librosa (serve FFmpeg)

Il clip della voce, l'audio generato e il checkpoint F5-TTS non sono inclusi: per la parte 3 servono un clip di riferimento a scelta con la sua trascrizione (`ref_text`) e un checkpoint F5-TTS italiano da Hugging Face (`model_*.safetensors` con il suo `vocab.txt`).

## Note
- Con 18 esempi e 8 epoche la loss scende da 4,8 a 0,13: il modello impara le battute a memoria più che lo stile. Servono molti più esempi, o meno epoche, per farlo improvvisare.
- Nel `.jsonl` le lettere accentate sono diventate `?` nella conversione dal CSV, e l'allenamento le ha viste così. Rigenerandolo dal CSV in UTF-8 il problema sparisce.
