import librosa
import soundfile as sf
import argparse
import os

def convert_m4a_to_wav(input_path, output_path):
    """
    Converte un file audio da .m4a a .wav utilizzando librosa e soundfile.

    Per funzionare, richiede che FFmpeg sia installato e accessibile nel PATH di sistema.

    Args:
        input_path (str): Percorso del file .m4a di input.
        output_path (str): Percorso del file .wav di output.
    """
    print(f"Inizio conversione di: {input_path}")
    try:
        # Carica il file audio. librosa usa ffmpeg per formati come m4a.
        # sr=None mantiene la sample rate originale del file.
        audio, sample_rate = librosa.load(input_path, sr=None)

        print(f"File caricato. Sample rate: {sample_rate}, Durata: {len(audio)/sample_rate:.2f}s")

        # Scrive il file audio in formato WAV.
        sf.write(output_path, audio, sample_rate)

        print(f"Conversione completata. File salvato in: {output_path}")

    except Exception as e:
        print(f"ERRORE: Si è verificato un problema durante la conversione.")
        print(f"Dettagli: {e}")
        print("\nAssicurati che FFmpeg sia installato sul tuo sistema e accessibile nel PATH.")
        print("Puoi scaricarlo da https://ffmpeg.org/download.html")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Script per convertire file audio .m4a in .wav.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "input_file",
        help="Percorso del file .m4a da convertire."
    )
    parser.add_argument(
        "-o", "--output_file",
        help="Percorso del file .wav di output. (Opzionale)\nSe non specificato, verrà creato un file .wav con lo stesso nome nella stessa cartella."
    )

    args = parser.parse_args()

    input_path = args.input_file

    # Controlla se il file di input esiste
    if not os.path.exists(input_path):
        print(f"ERRORE: Il file di input '{input_path}' non è stato trovato.")
    # Controlla se l'estensione è corretta
    elif not input_path.lower().endswith('.m4a'):
        print(f"ERRORE: Il file di input deve avere estensione .m4a.")
    else:
        # Determina il percorso di output
        if args.output_file:
            output_path = args.output_file
            # Assicurati che il file di output abbia l'estensione .wav
            if not output_path.lower().endswith('.wav'):
                print(f"ATTENZIONE: Il nome del file di output non termina con .wav. L'estensione verrà aggiunta/corretta.")
                output_path = os.path.splitext(output_path)[0] + ".wav"
        else:
            # Crea il nome del file di output sostituendo l'estensione
            output_path = os.path.splitext(input_path)[0] + ".wav"

        convert_m4a_to_wav(input_path, output_path)



