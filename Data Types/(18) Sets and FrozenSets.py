a = {20 , 30 , 40 , 50}
b = {40 , 50 , 60 , 70}
c = a | b # Union of sets a and b
print(f"The union of sets a and b is : {c}")

# This is the another example of union of sets
essential_spices = {"cinnamon" , "nutmeg" , "cloves" , "cardamom"}
optional_spices = {"cinnamon" , "nutmeg" , "cloves" , "cardamom" , "ginger masala"}
all_spices = essential_spices | optional_spices
print(f"The all spices are : {all_spices}")

# intersection of sets 
common_spices = essential_spices & optional_spices
print(f"The common spices are : {common_spices}")

# difference of sets
unique_essential_spices = essential_spices - optional_spices    
print(f"The unique essential spices are : {unique_essential_spices}")

print(f"Is the Clove in essential spices :{'cloves' in essential_spices }")
print(f"Is the Clove in essential spices :{'salt' in essential_spices }")
print(f"Is the nutmeg in oprtional species :{'nutmeg' in optional_spices}")

# frozen set in python
# A frozenset is an immutable version of a set.
# It is unordered collection of unique elements that cannot be modified after it is created.

