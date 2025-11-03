Menu = {
    "espresso":{
        "ingredients":{
            "water":50,
            "coffee" : 18,
        },
        "cost":1.5,
    },
    "latte" : {
        "ingredients":{
            "water":200,
            "milk":150,
            "coffee":24,
        },
        "cost":2.6,
    },
    "cappuccino":{
        "ingredients":{
            "water":150,
            "milk":100,
            "coffee":24,

        },
        "cost":3.0,

    }
}
resources = {
    "water":300,
    "milk":200,
    "coffee":100,

}
money=0.0

def print_report():
    """print the current materials report"""
    print(f"water:{resources['water']}:ml")
    print(f"milk: {resources['milk']}:ml")
    print(f"coffee:{resources['coffee']}:ml")
    print(f"money:${money:.2f}")

def is_resource_sufficient(order_ingredients):
    """Make sure there are enough resources for the drink."""
    for item in order_ingredients:
        if order_ingredients[item]> resources[item]:
            print(f"sorry there is not enough{item}.")
            return False
    return True 
    
def process_coins():
    """The user is asked to enter coins and collect their value"""
    print("please insert coins.")
    total=0
    total+= int (input("How many quarters?:"))*0.25
    total+= int (input("How many dimes?:"))*0.10
    total+= int (input("How many nickles?:"))*0.05
    total+= int(input("How many pennies?:"))*0.01
    return total


def is_transaction_successful(money_received, drink_cost):
        """He makes sure the amount is sufficient and returns the rest of the money if necessary."""
        if money_received >= drink_cost:
            change = round(money_received - drink_cost, 2)
            if change > 0:
                print(f"Here is ${change} in change.")
            global money
            money += drink_cost
            return True
        else:
            print("Sorry that's not enough money. Money refunded.")
            return False


def make_coffee(drink_name, order_ingredients):
    """Delete resources and make the drink"""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name} ☕. Enjoy!")



is_on = True

while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino/report): ").lower()

    if choice == "off":
        is_on = False
    elif choice == "report":
        print_report()
    elif choice in Menu:
        drink = Menu[choice]
        if is_resource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if is_transaction_successful(payment, drink["cost"]):
                make_coffee(choice, drink["ingredients"])
    else:
        print("Invalid choice. Please try again.")

    
