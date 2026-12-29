import pytest

from src.catalogue import ProductCatalogue
from src.validators import validate_product
from src.exceptions import InvalidProductError


@pytest.fixture
def catalogue():
    return ProductCatalogue()


def make_product(product_id=1, name="Laptop", price=50000,
                 category="Electronics", stock=10):
    return {
        "id": product_id,
        "name": name,
        "price": price,
        "category": category,
        "stock": stock
    }


def test_zero_price():
    assert validate_product(make_product(price=0)) is True


def test_zero_stock():
    assert validate_product(make_product(stock=0)) is True


def test_decimal_price():
    assert validate_product(make_product(price=99.99)) is True


def test_whitespace_product_name():
    with pytest.raises(InvalidProductError):
        validate_product(make_product(name="   "))


def test_whitespace_category():
    with pytest.raises(InvalidProductError):
        validate_product(make_product(category="   "))


def test_boolean_product_id():
    with pytest.raises(InvalidProductError):
        validate_product(make_product(product_id=True))


def test_boolean_price():
    with pytest.raises(InvalidProductError):
        validate_product(make_product(price=True))


def test_boolean_stock():
    with pytest.raises(InvalidProductError):
        validate_product(make_product(stock=True))


def test_add_multiple_products(catalogue):
    catalogue.add_product(make_product(1, "Laptop"))
    catalogue.add_product(make_product(2, "Mouse"))

    assert catalogue.count_products() == 2


def test_search_category(catalogue):
    catalogue.add_product(make_product())

    result = catalogue.search_products("electronics")

    assert len(result) == 1


def test_search_case_insensitive(catalogue):
    catalogue.add_product(make_product())

    result = catalogue.search_products("LAPTOP")

    assert len(result) == 1


def test_returned_product_is_copy(catalogue):
    catalogue.add_product(make_product())

    product = catalogue.get_product(1)
    product["name"] = "Changed"

    assert catalogue.get_product(1)["name"] == "Laptop"


def test_returned_product_list_is_copy(catalogue):
    catalogue.add_product(make_product())

    products = catalogue.list_products()
    products[0]["name"] = "Changed"

    assert catalogue.get_product(1)["name"] == "Laptop"


def test_update_with_invalid_data(catalogue):
    catalogue.add_product(make_product())

    with pytest.raises(InvalidProductError):
        catalogue.update_product(1, {"price": -100})


def test_add_product_does_not_change_original(catalogue):
    product = make_product()
    catalogue.add_product(product)

    product["name"] = "Changed"

    assert catalogue.get_product(1)["name"] == "Laptop"