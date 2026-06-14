import sys
# # Integers 
# # Boolean 
# # Real Numbers floating numbers 
# # Complex Numbers 

# # This pound sign only tell about comment in python cannot be  executed by python interpreter. 
# # It is used to explain the code and make it more readable for humans.    
# # Integer

# # Operators in Python
# black_paper = 5
# white_paper = 10
# total_paper = black_paper + white_paper
# total_papers = black_paper - white_paper
# total_paperss = black_paper * white_paper
# total_papersss = black_paper / white_paper

# # Defination of f string is a string that is prefixed with the letter 'f' or 'F' and allows you to embed expressions inside string literals, using curly braces {}. 
# # The expressions inside the curly braces are evaluated at runtime and their values are inserted into the string.
# print("The total paper is {total_paper} sheets")
# print(f"The total paper is {total_paper} sheets")
# print(f"The total paper is {total_papers} sheets")
# print(f"The total paper is {total_paperss} sheets")
# print(f"The total paper is {total_papersss} sheets")

# # Another Example 
# # Division Operator
# total_tea_Bags = 20
# pots_bag = 4
# bag_per_pot = total_tea_Bags // pots_bag 
# print(f"the number of tea bags per pot is {bag_per_pot} bags")
 
# #  what is modulo operator in python
# # The modulo operator in Python is represented by the symbol %. It is used to find the remainder of a division operation between two numbers. The syntax for using the modulo operator is as follows:
# total_cadamon_pods = 25 
# pods_per_pot = 4 
# left_over_pods = total_cadamon_pods  % pods_per_pot

# milk_litres = 10
# servings = 20
# milk_per_servings = milk_litres /servings
# print(f"Milk per servings is {milk_per_servings} litres")

# # This can give me the quiotent only 
# total_tea_bags = 7
# pots = 4
# bag_per = total_tea_bags // pots
# print(f"the number of tea bags per pot is {bag_per} bags")

# total_tea_leaves_harvested = 1_0000_000
# print(f"Total tea leaves harvested: {total_tea_leaves_harvested}")


# Boolean Data Type in Python
# Boolean data type in Python is a built-in data type that can have one of two values
# In this case True means 1 and False means 0
is_boiling = True
stri_count = 10
# so the result is 11
total_action = stri_count + is_boiling #upcasting 
print(f"The total action is {total_action}")

# No Milk Present 
milk_present = "Hitesh" 
print(f"Is milk present? {bool(milk_present)}")

milk_present = "Amitoj Singh" 
print(f"Is milk present? {bool(milk_present)}")

milk_present = "HarmanDeep Singh" 
print(f"Is milk present? {bool(milk_present)}")

milk_present = None 
print(f"Is milk present? {bool(milk_present)}")

milk_present = None
print(f"Is milk present? {bool(milk_present)}")

# Logical Operators in Python
# Logical operators in Python are used to combine conditional statements. The three main logical operators are:
# and: Returns True if both statements are true
# or: Returns True if one of the statements is true
# not: Returns True if the statement is false
# True and True is True
# True and False is False
# False and False is False
# True or True is True
# True or False is True
# False or False is False
# not True is False
# not False is True

a = 20
b = 30
if a > 10 and  b < 20:
    print("Both conditions are true")
else:
    print("At least one condition is false")

water_hot = True 
tea_added = True   
can_serve = water_hot and tea_added
print(f"Can we serve the tea? {can_serve}")

# what is the Real Numbers in Python
# Real numbers in Python are represented by the float data type. They can be positive or negative and can have decimal points. For example:
ideal_temp = 100
current_temp = 98.6
print(f"the ideal temp is {ideal_temp} degree celsius")
print(f"th current_temp is {current_temp} degree celsius")
print(f"the diffrence between ideal temp and current temp {ideal_temp - current_temp} degree celsius")
print(sys.float_info)
