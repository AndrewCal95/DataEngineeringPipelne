# =================================
# ESERCIZIO 2 ETL CON PYSPARK
# =================================



from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Megashop_ETL") \
    .getOrCreate()

print("Spark avviato correttamente")

transazioni = spark.read.parquet("data_local/parquet/transactions_batch_0000.parquet",
                                 "data_local/parquet/transactions_batch_0001.parquet",
                                 "data_local/parquet/transactions_batch_0002.parquet",
                                 "data_local/parquet/transactions_batch_0003.parquet",
                                 "data_local/parquet/transactions_batch_0004.parquet"
                                      )

prodotti = spark.read.parquet("data_local/parquet/products.parquet")

regioni = spark.read.parquet("data_local/parquet/regions.parquet")

print("Parquet caricati corrrettamente")

transazioni_prodotti = transazioni.join(prodotti, "product_id", "inner")

print("JOIN transazioni + prodotti completato")
transazioni_prodotti.printSchema()

transazioni_complete = transazioni_prodotti.join(regioni, "region_id", "inner")

print("JOIN con regioni completato")
transazioni_complete.printSchema()

df_finale = transazioni_complete.select("transaction_id","region_name","category","amount","year")

print("DataFrame finale pulito:")
df_finale.show(10)

df_finale.toPandas().to_parquet("data_local/processed_sales.parquet", index=False, partition_cols=["year"])

print("File processed_sales salvato correttamente")



# ======================================
# ESERCIZIO 3 - DATA VISUALIZATION
# ======================================



fatturato_categoria = df_finale.groupby("category").sum("amount")
print("Fatturato per categoria:")
fatturato_categoria.show()

fatturato_categoria_pd = fatturato_categoria.toPandas()
print(fatturato_categoria_pd)

import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))

barre = plt.bar(
    fatturato_categoria_pd["category"],
    fatturato_categoria_pd["sum(amount)"]
)

for barra in barre:
    altezza = barra.get_height()
    plt.text(barra.get_x() + barra.get_width() / 2, altezza, f'{altezza:.2f}M', ha='center', va='bottom')

plt.title("Fatturato per Categoria")
plt.xlabel("Categoria")
plt.ylabel("Fatturato Totale")

plt.tight_layout()

plt.savefig("fatturato_per_categoria.png")

print("Grafico salvato correttamente")