from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker= CoffeeMaker()
money_machine = MoneyMachine()

is_open = True

while is_open:
    options = menu.get_items()
    prompt = input(f"What would you like?  ({options}): ")

    if prompt == "off":
        is_open = False
    elif prompt == 'report':
        coffee_maker.report()
        money_machine.report()
    elif prompt in ["latte", "espresso", "cappuccino"]:
        drink = menu.find_drink(prompt)
        can_be_made = coffee_maker.is_resource_sufficient(drink)
        cost_of_drink = drink.cost
        if can_be_made and money_machine.make_payment(cost_of_drink):
            coffee_maker.make_coffee(drink)
    else:
        print("=> invalid input!!!")




