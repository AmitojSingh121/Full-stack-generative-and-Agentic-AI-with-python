# What is operator overloading in Python
# Operator overloading is a powerful feature in Python that allows you to define custom behavior for built-in operators when they are used with user-defined classes. This means that you can specify how operators like +, -, *, /, and others should behave when applied to instances of your classes.
# This is achieved by defining special methods in your class that correspond to the operators you want to overload. For example, to overload the + operator, you would define the __add__ method in your class.
 
2 + 3 # This will give the result 5

base_liquid = ["water" , "milk"]
extra_liquid = ['lemon juice' , "orange juice"]
full_liquid = base_liquid  + extra_liquid
print(f"The full liquid is : {full_liquid}")

# This is another Example of operator overloading in Python
strong_brew = ["tea leaves" , "water"] * 3
# Thrice vari print hoye neh
print(f"The strong brew is : {strong_brew}")

# What is Byte Array in Python
# A byte array in Python is a mutable sequence of bytes. 
# It is a built-in data type in Python.
# Byte arrays are used to store binary data, such as images, audio files, or any other type of data that can be represented in bytes.
# You can create a byte array using the bytearray() function, which takes an iterable of integers (0-255) or a bytes-like object as an argument.

raw_spice_data = bytearray(b"CINNAMON")
raw_spice_data = raw_spice_data.replace(b"CINNAMON" , b"CINNAMONPOWDER")
print(f"The raw spice data is : {raw_spice_data}")


