import pytest

from src.catalogue import ProductCatalogue
from src.exceptions import (
    ProductNotFoundError,
    DuplicateProductError
)


@pytest.fixture
def catalogue():
    return ProductCatalogue()


@pytest.fixture
def product():
    return {
        "id": 1,
        "name": "Laptop",
        "price": 50000,
        "category": "Electronics",
        "stock": 10
    }


def test_add_product(catalogue, product):
    result = catalogue.add_product(product)
    assert result["name"] == "Laptop"
    assert catalogue.count_products() == 1


def test_duplicate_product(catalogue, product):
    catalogue.add_product(product)

    with pytest.raises(DuplicateProductError):
        catalogue.add_product(product)


def test_get_product(catalogue, product):
    catalogue.add_product(product)

    result = catalogue.get_product(1)
    assert result["id"] == 1


def test_product_not_found(catalogue):
    with pytest.raises(ProductNotFoundError):
        catalogue.get_product(99)


def test_update_product(catalogue, product):
    catalogue.add_product(product)

    updated = catalogue.update_product(1, {"price": 45000})
    assert updated["price"] == 45000


def test_delete_product(catalogue, product):
    catalogue.add_product(product)

    assert catalogue.delete_product(1) is True
    assert catalogue.count_products() == 0


def test_list_products(catalogue, product):
    catalogue.add_product(product)

    assert len(catalogue.list_products()) == 1


def test_search_products(catalogue, product):
    catalogue.add_product(product)

    result = catalogue.search_products("laptop")
    assert len(result) == 1


def test_search_no_results(catalogue, product):
    catalogue.add_product(product)

    assert catalogue.search_products("mobile") == []


def test_count_products(catalogue, product):
    catalogue.add_product(product)

    assert catalogue.count_products() == 1


def test_update_missing_product(catalogue):
    with pytest.raises(ProductNotFoundError):
        catalogue.update_product(99, {"price": 100})


def test_delete_missing_product(catalogue):
    with pytest.raises(ProductNotFoundError):
        catalogue.delete_product(99)


def test_invalid_search_keyword(catalogue):
    with pytest.raises(ValueError):
        catalogue.search_products(123)


def test_search_empty_keyword(catalogue, product):
    catalogue.add_product(product)

    assert catalogue.search_products("   ") == []