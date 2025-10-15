from importlib.resources import is_resource
from random import choice

from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

while True:
    print("\nWelcome to the Coffee Machine!")
    order_name = input(f"Please choose your coffee {menu.get_items()}:\n")
    if order_name == "report":
        coffee_maker.report()
        money_machine.report()
    elif order_name == "off":
        print("Goodbye!")
        break
    else:
        drink = menu.find_drink(order_name)
        if drink and coffee_maker.is_resource_sufficient(drink):
            print(f"The cost of {drink.name} is ${drink.cost:.2f}. Please insert coins.")
            if money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)
                print(f"Here is your {drink.name}. Enjoy!")