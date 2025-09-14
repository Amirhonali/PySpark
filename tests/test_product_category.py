import pytest
from pyspark.sql import SparkSession
from app.product_category import get_products_with_categories

@pytest.fixture(scope="module")
def spark():
    spark = SparkSession.builder.master("local[*]").appName("TestSpark").getOrCreate()
    yield spark
    spark.stop()

def test_products_with_categories(spark):
    products = spark.createDataFrame([
        (1, "Apple"),
        (2, "Banana")
    ], ["id", "name"])

    categories = spark.createDataFrame([
        (1, "Fruit")
    ], ["id", "name"])

    product_category = spark.createDataFrame([
        (1, 1)
    ], ["product_id", "category_id"])

    df = get_products_with_categories(products, categories, product_category).collect()
    result = [(r.product_name, r.category_name) for r in df]

    assert ("Apple", "Fruit") in result
    assert ("Banana", None) in result