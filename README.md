# Price Tracker

#### Video Demo:  [youtu.be/KX3Vx0GB3QA](https://youtu.be/KX3Vx0GB3QA)<URL HERE></url>

#### Description:

Price Tracker is a program that runs in the terminal and helps a person keep a record of what things cost. Prices of everyday goods such as sugar, rice, milk and oil change, and it is hard to remember what you paid last time. With this program you type the name of an item and its price in XAF (the currency used in Cameroon), and the program saves it. The next time you record the same item at a lower price, it tells you how much the price has dropped.

The menu has four options. **Add** asks for an item and a price. **Show** lists every saved record with a number. **Delete** removes a record by its number, which is useful after a typing mistake. **Quit** closes the program. Records are saved after every addition and deletion, so they are still there the next time the program runs.

## Files

`project.py` contains the program:

- `main` loads the history, shows the menu and responds to the user's choices until they quit.
- `add_item` converts the price to a number and adds a new record to the history.
- `price_drop` collects all the prices of one item and compares the two most recent ones. It returns the difference if the price went down, and 0 otherwise.
- `delete_item` removes a record using the number the user sees. Users count from 1 and Python counts from 0, so the function subtracts 1. It refuses numbers that are not in the list.
- `save_history` writes the whole history to a JSON file.
- `load_history` reads that file. If it does not exist yet, as on the first run, it returns an empty list.

`test_project.py` contains pytest tests for adding, price drops, saving and loading, including what happens when the price is not a number.

`requirements.txt` lists pytest, which is needed to run the tests.

`scratch.py` holds the small experiments I used while learning. The program does not need it.

## Design choices

I store each record as a dictionary with a name and a price, inside a list. A new price is added as a new record instead of replacing the old one, because without the old price there is no way to know whether it dropped.

I chose JSON rather than CSV because JSON keeps prices as numbers and gives back the same list of dictionaries when the file is loaded.

Item names are cleaned with `strip()` and `title()`, so that "milk", "MILK" and " Milk " are treated as the same item.

The functions that do the work receive values and return or update data, while `main` handles the conversation with the user. This makes them easier to test.

## Current limitations

Records have no date, the program does not yet reject negative prices, and prices are typed in by hand.

## How to run

Python 3.12 was used to build this project.

    pip install -r requirements.txt
    python project.py
    python -m pytest test_project.py

## How I used AI

I used Claude as a tutor for this final project. It explained concepts, asked me to predict what code would do before running it, and helped me understand errors and Git. It also gave me code skeletons and snippets, including most of `main` and `delete_item`, and it wrote the first draft of this README, which I then reviewed.

## What I want to add next

I plan to let users edit a record, pull live prices from a public API, send an alert when a price drops and split the program into separate modules.
