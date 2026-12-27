def main():
    ...


def add_item(history, name, price):
    ...


def price_drop(history, name):
    prices = []
    for record in history:
        if record["name"] == name:
            prices.append(record["price"])

    if len(prices) < 2:
        return 0

    old = prices[-2]
    new = prices[-1]

    if new < old:
        return old - new
    return 0


def save_history(history, filename):
    ...


def load_history(filename):
    ...


if __name__ == "__main__":
    main()
    