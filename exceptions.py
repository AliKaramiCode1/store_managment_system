class StoreError(Exception):
    pass
class OutOfStockError(StoreError):
    pass
class NegativeValueError(StoreError):
    pass
class ProductNotFoundError(StoreError):
    pass
class DuplicateProductError(StoreError):
    pass
class InvalidFileError(StoreError):
    pass
class InvalidMenuChoiceError(StoreError):
    pass