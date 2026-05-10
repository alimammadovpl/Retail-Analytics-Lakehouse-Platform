import pytest

pytest.importorskip("pyspark")

from transformations.gold import build_dim_customers, build_dim_products, build_fact_orders
from transformations.silver import clean_customers, clean_orders, clean_products


def test_transformation_functions_are_importable() -> None:
    assert callable(clean_orders)
    assert callable(clean_customers)
    assert callable(clean_products)
    assert callable(build_dim_customers)
    assert callable(build_dim_products)
    assert callable(build_fact_orders)
