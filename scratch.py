# items = []
# item = {"name": "rice", "price": 500}
# items.append(item)
# item = {"name": "oil", "price": 1200}
# items.append(item)

# print(len(items))
# print(items[0]["price"] + items[1]["price"])

# history = []

# history.append({"name": "sugar", "price": 800})
# history.append({"name": "sugar", "price": 700})   # sugar now costs 700

# old = history[0]["price"]
# new = history[1]["price"]

# if new < old:
#     print(f"Price dropped by {old - new}")

# def price_drop(history, name):
#     prices = []
#     for record in history:
#         if record["name"] == name:
#             prices.append(record["price"])

#     if len(prices) < 2:
#         return 0

#     old = prices[-2]
#     new = prices[-1]

#     if new < old:
#         return old - new
#     return 0

# history = [
#     {"name": "sugar", "price": 800},
#     {"name": "rice", "price": 500},
#     {"name": "sugar", "price": 900},
#     {"name": "sugar", "price": 750},
# ]

# print(price_drop(history, "sugar"))

# def add_item(history, name, price):
#     history.append({"name": name, "price": float(price)})


# history = []

# for price in ["abc", "1200"]:
#     try:
#         add_item(history, "oil", price)
#         print("Saved")
#     except ValueError:
#         print("Please enter a number")

# print(len(history))

# import json

# history = [{"name": "oil", "price": 1200.0}]

# with open("practice.json", "w") as file:
#     json.dump(history, file)

# history = []
# print(len(history))

# with open("practice.json") as file:
#     history = json.load(file)

# print(len(history))
# print(history[0]["name"])

# import json

# try:
#     with open("practice.json") as file:
#         history = json.load(file)
# except FileNotFoundError:
#     history = []

from project import add_item, save_history, load_history

history = load_history("history.json")
add_item(history, "sugar", "800")
save_history(history, "history.json")

print(len(load_history("history.json")))