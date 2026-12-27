def main():
    ...


def add_item(history, name, price):
    history.append({"name": name, "price": float(price)})


history = []

for price in ["abc", "1200"]:
    try:
        add_item(history, "oil", price)
        print("Saved")
    except ValueError:
        print("Please enter a number")

print(len(history))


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
