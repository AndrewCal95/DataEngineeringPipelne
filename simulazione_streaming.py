import os
import time
import pandas as pd

cartella_json = "data_local/json"
file_processati = set()

print("Streaming simulato avviato...")

try:

    while True:
        file_json = [
        f for f in os.listdir(cartella_json)
        if f.endswith(".jsonl")
    ]

        nuovi_file = [f for f in file_json if f not in file_processati]

        for file in nuovi_file:

            percorso = os.path.join(cartella_json, file)

            df = pd.read_json(percorso, lines=True)

            conteggio_regioni = df.groupby("region_id").size()

            print("\nNuovo file trovato:", file)

            print(conteggio_regioni)

        file_processati.add(file)

        time.sleep(5)
    
except KeyboardInterrupt:
    print("\nStreaming terminato dall'utente")