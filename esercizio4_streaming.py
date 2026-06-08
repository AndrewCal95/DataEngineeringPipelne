from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

spark = SparkSession.builder \
    .appName("Megashop_Streaming") \
    .getOrCreate()

schema = StructType([
    StructField("transaction_id", StringType(), True),
    StructField("customer_id", IntegerType(), True),
    StructField("product_id", IntegerType(), True),
    StructField("region_id", IntegerType(), True),
    StructField("quantity", IntegerType(), True),
    StructField("amount", DoubleType(), True),
    StructField("ts", StringType(), True),
    StructField("year", IntegerType(), True),
    StructField("month", IntegerType(), True),
    StructField("payment_type", StringType(), True)
])

stream_df = spark.readStream \
    .schema(schema) \
    .json("data_local/json")

conteggio_regioni = stream_df.groupBy("region_id").count()

query = conteggio_regioni.writeStream \
    .outputMode("complete") \
    .format("console") \
    .start()

print("Streaming avviato. In ascolto sulla cartella data_local/json...")

query.awaitTermination()