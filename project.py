import json
from unicodedata import name

def main():
    history = load_history("history.json")

    while True:
        choice = input("1. Add  2. Show  3. Quit: ").strip().title()

        if choice == "1":
            name = input("Item: ").strip().title()
            price = input("Price: ")
            try:
                add_item(history, name, price)
                save_history(history, "history.json")         
                drop = price_drop(history, name)
                if drop > 0:
                    print(f"Price dropped by {drop}")
            except ValueError:
                print("Please enter a number")
        elif choice == "2":
            for record in history:
                print(f"{record['name']}: {record['price']} XAF")
        elif choice == "3":
            break
        else:
            print("Please choose 1, 2 or 3")


def add_item(history, name, price):
    history.append({"name": name, "price": float(price)})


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
    with open(filename, "w") as file:
        json.dump(history, file, indent=4)


def load_history(filename):
    try:
        with open(filename) as file:
            return json.load(file)
    except FileNotFoundError:
        return []


if __name__ == "__main__":
    main()
