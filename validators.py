
from src.exceptions import InvalidProductError


def validate_product(product):
    """Validate product information."""

    if not isinstance(product, dict):
        raise InvalidProductError("Product must be a dictionary.")

    required_fields = ["id", "name", "price", "category", "stock"]

    for field in required_fields:
        if field not in product:
            raise InvalidProductError(
                f"Missing required field: {field}"
            )

    if (
     not isinstance(product["id"], int)
     or isinstance(product["id"], bool)
     or product["id"] <= 0
     ):
     raise InvalidProductError("Product ID must be a positive integer.")

    if not isinstance(product["name"], str) or not product["name"].strip():
        raise InvalidProductError("Product name cannot be empty.")

    if (
        not isinstance(product["price"], (int, float))
        or isinstance(product["price"], bool)
        or product["price"] < 0
    ):
        raise InvalidProductError("Price must be a non-negative number.")

    if not isinstance(product["category"], str) or not product["category"].strip():
        raise InvalidProductError("Category cannot be empty.")

    if (
        not isinstance(product["stock"], int)
        or isinstance(product["stock"], bool)
        or product["stock"] < 0
    ):
        raise InvalidProductError("Stock must be a non-negative integer.")

    return True