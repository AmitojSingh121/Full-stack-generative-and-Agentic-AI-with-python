# This is the string value of chai_type variable which is defined in the global scope.
# This value just read only 
# chai_type = "Ginger Chai"  
# # I can take any parameter like order
# def prepare_chai(order):
#     print("Preparing", order, "Chai")
# prepare_chai(chai_type)
# print(chai_type)
# list in [] mutuable data type
chai = [1 , 2, 3]
def edit_chai(cup):
    cup[1]  = 40

edit_chai(chai)
print(chai)

# Another Example of mutable data type is dictionary
# These are the Argument method
chai = [20 , 30 , 40]
def edit_chai(cup):
    cup[2]  = 90

# These are the arguments which are passed to the function, and these arguments are mutable data types.
edit_chai(chai)
print(chai)

# I make a function which takes three arguments and these arguments are mutable data types.
# Keyword Method 
def make_chai(tea , milk , sugar):
    print(tea , milk , sugar)
# You can also send arguments with the key = value syntax.
# These are the Positional arguments which are passed to the function, and these arguments are mutable data types.
make_chai("Darjelling" , "Yes" , "Low") 
make_chai(tea = "Green" , milk = "No" , sugar = "High")

def special_chai(*Ingredients , **extras):
    print("Ingredients are", Ingredients)
    print("Extras are", extras)

special_chai("Cinnamon" , "Cardamom" , sweetner = "Honey" , foam = "Yes")

# Ingredients are ('Cinnamon', 'Cardamom')
# Extras are {'sweetner': 'Honey', 'foam': 'Yes'}

# This is the Empty Array which is passed to the function as a default argument.
def chai_order(order = []):
    order.append("Darjelling")
    print("Order is" , order)

chai_order()
chai_order()

def chai_order(order = None):
    if order is None:
        order = []
    print(order)
    

chai_order()
chai_order()
