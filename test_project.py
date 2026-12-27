from project import price_drop
import pytest
from project import add_item, price_drop


def test_price_drop():
    history = [
        {"name": "sugar", "price": 900},
        {"name": "rice", "price": 500},
        {"name": "sugar", "price": 750},
    ]
    assert price_drop(history, "sugar") == 150
    assert price_drop(history, "rice") == 0
    history.append({"name": "sugar", "price": 650})
    assert price_drop(history, "sugar") == 100




def test_add_item():
    history = []
    add_item(history, "oil", "1200")
    assert history[0]["price"] == 1200.0

    with pytest.raises(ValueError):
        add_item(history, "oil", "abc")

    assert len(history) == 1