import os
import sys
import tempfile
from pathlib import Path

# Использование Python из виртуального окружения проекта
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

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

try:
    print(f"Версия Spark: {spark.version}")
    print(f"Режим работы: {spark.sparkContext.master}")

    df = spark.range(1000)

    print(f"Количество исходных записей: {df.count()}")

    # Проверка записи и чтения файлов Parquet
    with tempfile.TemporaryDirectory() as temp_dir:
        test_path = Path(temp_dir, "parquet").as_uri()

        df.write.mode("overwrite").parquet(test_path)

        loaded_df = spark.read.parquet(test_path)
        row_count = loaded_df.count()

        print(f"Количество записей после чтения: {row_count}")

        assert row_count == 1000

        print("Запись и чтение Parquet выполнены успешно")

    print("Проверка работоспособности Spark завершена успешно")

finally:
    spark.stop()