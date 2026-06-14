# These Are Lists in Python
ingredients = ["flour", "sugar", "eggs", "milk"]
# Add the butter to the list of ingredients
ingredients.append("butter")
ingredients.append("vanilla extract")

# Added at the last of the list 
print(f"The ingredients added in the list are : {ingredients}")

# Remove the butter from the list of ingredients
ingredients.remove("butter")
print(f"The ingredients after removing the butter are : {ingredients}")

# Extend Method in List
# Extend list by appending elements from the iterable.
spice_option = ["cinnamon", "nutmeg", "cloves"]
chai_ingredients = ["Water" , "milk"]
spice_option.extend(chai_ingredients)
# print(f"The chai ingredients are : {spice_option}")

# Insert Method in List
# Insert an item at a given position. The first argument is the index of the element before which to insert.
chai_ingredients.insert(0 , "Tea Leaves")
chai_ingredients.insert(1 , "sugar")
chai_ingredients.insert(2 , "ginger masala")
print(f"The chai ingredients are : {chai_ingredients}")

# pop method in list
last_added = chai_ingredients.pop()
print(f"{last_added}")
print(f"{chai_ingredients}")

# reverse method in list
chai_ingredients.reverse()
print(f"The chai ingredients in reverse order are : {chai_ingredients}")

# sort method in list
chai_ingredients.sort()
print(f"The chai ingredients in sorted order are : {chai_ingredients}")

# max and min This I take the example with Numbers
numbers = [ 1 , 2 ,3 , 4 ,5]
print(f"The maximum number in the list is : {max(numbers)}")
print(f"The minimum number in the list is : {min(numbers)}")


