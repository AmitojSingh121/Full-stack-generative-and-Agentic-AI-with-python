chai_order = dict(type = "Green Tea" , size = "Large" , milk = "Whole Milk" , sugar = "2 tsp")
# print(f"The chai order is : {chai_order}")

a = chai_order["type"]
print(f"the type of chai is {a}")

b = chai_order["size"]
print(f"the size of chai is {b}")

c = chai_order["milk"]
print(f"the type of milk in chai is {c}")

d = chai_order["sugar"]
print(f"the type of sugar in chai is {d}")


chai_recipe = {}
chai_recipe["type"] = "Green Tea"
chai_recipe["size"] = "Large"
print(f"The chai recipe is : {chai_recipe}")

del chai_recipe["size"]
print(f"The chai recipe is : {chai_recipe}")

del chai_recipe["type"]
print(f"The chai recipe is : {chai_recipe}")

# what is the difference between a dictionary and a list in Python
# A dictionary is a collection of key-value pairs, where each key is unique and maps to a value.
# A list is an ordered collection of items, where each item has an index.

print(f"Is the sugar in chai order? {'sugar' in chai_order}")
print(f"Is the gajrela in chai order? {'gajrela' in chai_order}")

# Keys
print(f'Order Details (keys) : {chai_order.keys()}')
# type , size , milk , sugar

print(f"Order Details (Values) : {chai_order.values()}")

# pop the item
last_item = chai_order.popitem()    
print(f"Removed the item :{last_item}")

# update method 
extra_spices = {"cardamom" : "crushed" , "ginger" : "sliced"}
chai_recipe.update(extra_spices)
print(f"Updated Chai Recipe: {extra_spices}")

chai_size = chai_order.get("note" , "customer_note")
print(f"chai size is : {chai_size}")











