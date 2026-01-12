import math

class Category:
    
    def __init__(self, name):
        self.name  = name
        self.ledger = [] # List of transactions

    def deposit(self, amount, description = ""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description = ""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False
    
    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)
    
    def transfer(self, amount, other):
        description = f"Transfer to {other.name}"
        other_description = f"Transfer from {self.name}"
        if self.withdraw(amount, description):
            other.deposit(amount, other_description)
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()
    
    def __str__(self):
        result = ""
        for item in self.ledger:
            space = " " * (30 - len(item['description']) - len(f"{item['amount']:.2f}") - 1)
            result += f"\n{item['description'] if len(item['description']) < 24 - len(str(item['description'])) else item['description'][0:23]} {space}{item['amount']:.2f}"
        
        result += f"\nTotal: {self.get_balance()}"
        return (f"{'*' * math.floor((30 - len(self.name))/2)}{self.name}{'*' * math.ceil((30 - len(self.name))/2)}".strip() + result)

def create_spend_chart(categories):
    # Setting basic variables
    y_axis = ""
    x_axis = ""
    name_arr = []
    total_withdraw = 0
    categories_withdraw = []

    # Getting the values.
    for category in categories:
        temp_category_withdraw = 0
        for transaction in category.ledger:
            if transaction['amount'] < 0:
                temp_category_withdraw += transaction['amount']
                total_withdraw += transaction['amount']
        categories_withdraw.append({
            'name': category.name,
            'withdraw': temp_category_withdraw
        })
        
    for category_withdraw in categories_withdraw:
        withdraw_amount = category_withdraw['withdraw']
        percentage = int(withdraw_amount / total_withdraw * 10) * 10
        category_withdraw['percentage'] = percentage

    # Give chart title
    chart = "Percentage spent by category\n"

    # Creating diagram 
    for num in range(100,-1,-10):
        y_axis += f"{' ' * (3 - len(f'{num}'))}{num}|"
        for category_withdraw in categories_withdraw:
            if category_withdraw['percentage'] >= num:
                y_axis += " o "
            else:
                y_axis += "   "
        y_axis += " \n"

    for category in categories:
        temp_arr = []
        temp_arr += f"{category.name}"
        name_arr.append(temp_arr)

    x_axis += f"{' ' * 4}{'-' * ((len(categories) * 3) + 1)}"
    max_name_len = max(len(name) for name in name_arr)

    for i in range(0, max_name_len):
        x_axis += f"\n{' ' * 4}"
        for name in name_arr:
            try:
                x_axis += f" {name[i]} "
            except:
                x_axis += " " * 3
        x_axis += " "

    chart += y_axis + x_axis
    return chart

food = Category("Food")
clothing = Category("Clothing")
entertainment = Category("Entertainment")

food.deposit(1000, "Initial deposit")
clothing.deposit(500, "Initial deposit")
entertainment.deposit(300, "Initial deposit")

food.withdraw(150, "Groceries")
food.withdraw(75.5, "Dining out")
clothing.withdraw(50, "New shirt")
entertainment.withdraw(100, "Movie tickets")

food.transfer(200, clothing)

print(food)
print(clothing)
print(entertainment)

print(create_spend_chart([food, clothing, entertainment]))

print("Food balance:", food.get_balance())
print("Clothing balance:", clothing.get_balance())
print("Entertainment balance:", entertainment.get_balance())