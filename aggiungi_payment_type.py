import os
import pandas as pd
import numpy as np

cartella_json = "data_local/json"

tipi_pagamento = [
    "Credit Card",
    "PayPal",
    "Bank Transfer",
    "Cash"
]

np.random.seed(42)

for file in os.listdir(cartella_json):

    if file.endswith(".jsonl"):

        percorso = os.path.join(cartella_json, file)

        df = pd.read_json(percorso, lines=True)

        df["payment_type"] = np.random.choice(tipi_pagamento, size=len(df))

        df.to_json(percorso, orient="records", lines=True)

        print(f"Aggiornato: {file}")

print("Completato")