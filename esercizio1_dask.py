import dask.dataframe as dd

percorso_json = "data_local/json/*.jsonl"

df = dd.read_json(
    percorso_json,
    lines=True
)

media_importi = df.groupby("payment_type")["amount"].mean()

risultato = media_importi.compute()

print("Media importi per metodo di pagamento:\n")

for metodo, media in risultato.round(2).items():
    print(f"{metodo} : {media}")