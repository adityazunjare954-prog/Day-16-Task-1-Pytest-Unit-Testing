import pytest

from src.validators import validate_product
from src.exceptions import InvalidProductError


def valid_product():
    return {
        "id": 1,
        "name": "Laptop",
        "price": 50000,
        "category": "Electronics",
        "stock": 10
    }


def test_valid_product():
    assert validate_product(valid_product()) is True


def test_missing_product_field():
    product = valid_product()
    del product["name"]

    with pytest.raises(InvalidProductError):
        validate_product(product)


def test_invalid_product_id():
    product = valid_product()
    product["id"] = -1

    with pytest.raises(InvalidProductError):
        validate_product(product)


def test_empty_product_name():
    product = valid_product()
    product["name"] = ""

    with pytest.raises(InvalidProductError):
        validate_product(product)


def test_negative_price():
    product = valid_product()
    product["price"] = -100

    with pytest.raises(InvalidProductError):
        validate_product(product)


def test_invalid_price_type():
    product = valid_product()
    product["price"] = "free"

    with pytest.raises(InvalidProductError):
        validate_product(product)


def test_negative_stock():
    product = valid_product()
    product["stock"] = -5

    with pytest.raises(InvalidProductError):
        validate_product(product)


def test_invalid_stock_type():
    product = valid_product()
    product["stock"] = 2.5

    with pytest.raises(InvalidProductError):
        validate_product(product)


def test_non_dictionary_product():
    with pytest.raises(InvalidProductError):
        validate_product("Laptop")


def test_empty_category():
    product = valid_product()
    product["category"] = ""

    with pytest.raises(InvalidProductError):
        validate_product(product)