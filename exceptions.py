class CatalogueError(Exception):
    """Base exception for catalogue-related errors."""


class ProductNotFoundError(CatalogueError):
    """Raised when a product cannot be found."""


class InvalidProductError(CatalogueError):
    """Raised when product information is invalid."""


class DuplicateProductError(CatalogueError):
    """Raised when a product ID already exists."""