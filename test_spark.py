from pyspark.sql import SparkSession

# Создание локальной сессии Spark
spark = (
    SparkSession.builder
    .appName("NYC Taxi Big Data ML")
    .master("local[2]")
    .config("spark.driver.memory", "2g")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

# Проверка параметров вычислительного окружения
print(f"Версия Spark: {spark.version}")
print(f"Режим работы: {spark.sparkContext.master}")

# Проверка выполнения вычислений
df = spark.range(1000)

print(f"Количество записей: {df.count()}")
print("Проверка работоспособности Spark завершена успешно")

# Завершение вычислительной сессии
spark.stop()