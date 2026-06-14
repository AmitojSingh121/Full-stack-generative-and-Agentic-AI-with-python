# () This is known as parenthesis in python.
# [] This is brackets
# {} This is Braces 
# Tuple is immutable data type in python that is used to store a collection of items.
#  It is similar to a list but cannot be modified after it is created. 
# Tuples are defined using parentheses () and can contain elements of different data types.

masala_spices = ("cumin", "turmeric", "coriander")
(spice1 , spice2, spice3) = masala_spices
print(f"The Masala Spices are : {masala_spices}")
print(f"The first spice is : {spice1} , {spice2} , {spice3}")

# This is the Another Example of Tuple in Python
a = (12 , 13 , 15)
(x , y , z) = a
print(f"The value of x is {x} , y is {y} and z is {z}")

ginger_ratio , cadramom_ratio = 2 , 1
print(f"the ginger ratio is {ginger_ratio} and the cardamom ratio is {cadramom_ratio}")

# I want to swap the value of ginger ratio and cardamom ratio
ginger_ratio , cadramom_ratio = cadramom_ratio , ginger_ratio
print(f"the ginger ratio is {ginger_ratio} and the cardamom ratio is  {cadramom_ratio}")

# memership question in tuple 
print(f"Is turmeric is present in the masala speices ? {'turmeric' in masala_spices}")


