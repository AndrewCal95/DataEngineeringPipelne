import pandas as pd
import os

cartella_json = "data_local/json"

totale_generale = 0

for file in os.listdir(cartella_json):
    if file.endswith(".jsonl"):

        percorso = os.path.join(cartella_json, file)
        df = pd.read_json(percorso, lines=True)
        somma_file = df["amount"].sum()

        print(f"{file} -> {somma_file:.2f}")

        totale_generale += somma_file

print("\nTotale generale:", round(totale_generale, 2))