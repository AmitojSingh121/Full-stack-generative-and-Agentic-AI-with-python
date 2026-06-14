# indexing and slicing in strings
chai_description = "Aromatics and Bold"
print(f"The chai is {chai_description[0:8:2]}")
print(f"The chai is {chai_description[12:]}")

# start , end , step
print(f"The chai is {chai_description[0:8:2]}")
# What's the point of -1 in slicing
#The -1 is short hand Reversing the String 
# The step from negative indexing is -1 
print(f"The chai is {chai_description[0:8:-1]}")
print(f"The chai is 2nd  {chai_description[8:0:-1]}")

# These are the special characters  or symbols in python 
# Encoding and Decoding in Python
label_text = "Chai Special"
# This is the Encoding String 
encoded_label = label_text.encode("utf-8")
print(f"Non Encoded label: {label_text}")
print(f"Encoded label: {encoded_label}") 
# This is the decoding String 
decode_label = encoded_label.decode("utf-8")
print(f"Decoded label: {decode_label}")






