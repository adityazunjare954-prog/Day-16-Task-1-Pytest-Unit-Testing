import time
from src.catalogue import ProductCatalogue


def test_catalogue_handles_20000_products():
    catalogue = ProductCatalogue()

    start_time = time.perf_counter()

    for product_id in range(1, 20001):
        product = {
            "id": product_id,
            "name": f"Product {product_id}",
            "price": 100 + product_id,
            "category": "Electronics",
            "stock": 50
        }

        catalogue.add_product(product)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    assert catalogue.count_products() == 20000

    print(f"\n20,000 products added successfully.")
    print(f"Execution time: {execution_time:.4f} seconds")