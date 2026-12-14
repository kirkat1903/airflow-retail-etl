import pytest
from pipeline_logic import normalize

def test_normalize():
    assert normalize([{"id": 1, "products": [{"id": 2, "quantity": 3, "price": 4}]}]) == [(1, 2, 3, 4.0)]

def test_invalid_quantity():
    with pytest.raises(ValueError):
        normalize([{"id": 1, "products": [{"id": 2, "quantity": 0, "price": 4}]}])
