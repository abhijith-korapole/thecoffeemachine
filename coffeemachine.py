class Menu:
    def __init__(self):
        self.items = {
            "espresso": {
                "ingredients": {"coffee": 18, "water": 30},
                "cost": 1.50,
            },
            "latte": {
                "ingredients": {"coffee": 24, "water": 20, "milk": 40},
                "cost": 2.50,
            },
            "cappuccino": {
                "ingredients": {"coffee": 24, "water": 20, "milk": 100},
                "cost": 3.00,
            },
        }

    def get_item(self, name):
        """Return the menu item for a drink name, or None if it does not exist."""
        return self.items.get(name.lower())

    def get_names(self):
        """Return the available drink names."""
        return ", ".join(self.items)


menu = Menu()
resources = {"water": 1000, "milk": 1000, "coffee": 1000}

print("Welcome to the Coffee Machine!")
drink_numbers = {"1": "espresso", "2": "latte", "3": "cappuccino"}
while True:
    request = input(
        "What would you like? (1: espresso, 2: latte, 3: cappuccino, "
        "stock, or exit): "
    ).strip().lower()
    request = drink_numbers.get(request, request)

    if request in {"exit", "quit"}:
        print("Goodbye!")
        break
    elif request == "stock":
        print("Remaining ingredients:")
        for ingredient, amount in resources.items():
            print(f"{ingredient.title()}: {amount}")
    elif request in menu.items:
        drink = menu.get_item(request)
        print(f"You selected {request}. Cost: ${drink['cost']:.2f}")

        missing = [
            ingredient
            for ingredient, amount in drink["ingredients"].items()
            if resources[ingredient] < amount
        ]
        if missing:
            print("Sorry, there is not enough " + " or ".join(missing) + ".")
        else:
            inserted_amount = float(input("Enter the amount you are inserting: $"))
            if inserted_amount < drink["cost"]:
                print("Sorry, that's not enough money. Money refunded.")
            else:
                for ingredient, amount in drink["ingredients"].items():
                    resources[ingredient] -= amount

                change = inserted_amount - drink["cost"]
                if change:
                    print("Here is your change: ${:.2f}".format(change))
                print("Transaction successful. Please collect your drink.")
    else:
        print("Sorry, that item is not on the menu.")
        
