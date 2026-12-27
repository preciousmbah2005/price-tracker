from project import price_drop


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
    