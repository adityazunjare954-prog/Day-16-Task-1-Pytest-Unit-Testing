from src.validators import validate_product
from src.exceptions import (
    ProductNotFoundError,
    DuplicateProductError
)


class ProductCatalogue:

    def __init__(self):
        self.products = {}

    def add_product(self, product):
        validate_product(product)

        product_id = product["id"]

        if product_id in self.products:
            raise DuplicateProductError(
                f"Product ID {product_id} already exists."
            )

        self.products[product_id] = product.copy()
        return self.products[product_id]

    def get_product(self, product_id):
        if product_id not in self.products:
            raise ProductNotFoundError(
                f"Product ID {product_id} not found."
            )

        return self.products[product_id].copy()

    def update_product(self, product_id, updates):
        if product_id not in self.products:
            raise ProductNotFoundError(
                f"Product ID {product_id} not found."
            )

        updated_product = self.products[product_id].copy()
        updated_product.update(updates)

        validate_product(updated_product)

        self.products[product_id] = updated_product
        return updated_product.copy()

    def delete_product(self, product_id):
        if product_id not in self.products:
            raise ProductNotFoundError(
                f"Product ID {product_id} not found."
            )

        del self.products[product_id]
        return True

    def list_products(self):
        return [product.copy() for product in self.products.values()]

    def search_products(self, keyword):
        if not isinstance(keyword, str):
            raise ValueError("Search keyword must be a string.")

        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            product.copy()
            for product in self.products.values()
            if keyword in product["name"].lower()
            or keyword in product["category"].lower()
        ]

    def count_products(self):
        return len(self.products)