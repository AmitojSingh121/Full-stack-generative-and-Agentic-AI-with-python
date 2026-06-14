# Data Types in Python
# sugar_amount is variable and it is assigned with the value of 2. The data type of this variable is integer because it holds a whole number without any decimal point.
sugar_amount = 12 # This is an integer data type
print(f"The sugar amount is {sugar_amount} teaspoons")

# what is mutable and immutable data types in python
# Mutable data types can be changed after they are created, while immutable data types cannot be changed after they are created.
# Mutable data types in Python include lists, dictionaries, and sets. For example, you can change the elements of a list after it has been created:

sugar_amount = 20
print(f"Second sugar amount is {sugar_amount} teaspoons")

# How Can I find the Identity of  value 12 
# How Can I find the Identity of Value 20
print(f"The identity of value 12 is {id(12)}")
print(f"The identity of value 20 is {id(20)}")
print(f"The identity of variable sugar_amount is {id(sugar_amount)}")
print(f"The identity of variable sugar_amount is {id(sugar_amount)}")

# New Example 
# I want to see the identify of a  and  b
a = 10 
b = 20
print(f"the value of a is {a}")
print(f"the value of b is {b} ")
print(f"the value of a is {id(a)}")
print(f"the value of b is {id(b)}")

# A Code that is Mutable and Immutable Data Types in Python
# set is also a datatype
spice_mix = set( )
print(f"Initial spice mix: {spice_mix}")
# This is Mutable Part
spice_mix.add("cumin")
spice_mix.add("turmeric")
spice_mix.add("coriander")

# This is Immutable Part
print(f"Updated spice mix: {spice_mix}")
print(f"I want to see the id of spice_mix: {id(spice_mix)}")




