# The enumerate() function takes a collection (e.g. a tuple) and returns it as an enumerate object.
# menu = ["Green" , "Lemon" , "Ginger" , "Masala" , "Elaichi"]
# for m in menu:
#     print(f"Menu in Items {m}")

# enumerate(iterable, start)

# What is the Question Says 
# You are creating a tea menu board .
# Each item must be numbered.
# Task:
# Use enumerate() to print menu items with numbers
# This is our list of menu items
menu_board = ["Green" , "Lemon" , "Ginger" , "Masala" , "Elaichi"]
for idx , item in enumerate(menu_board , start = 1  ):
    print(f"{idx} : {item} chai") 

# The syntax of enumerate()
# enumerate(iterable , start)

# Question convert the Tuple into enumerate 
list1 = ("Amitoj" , "Simran" , "Gurpreet")
tuple(enumerate(list1))
print("This tuple into enumerate:- " , tuple(enumerate(list1)))

list2 = ["Amitoj" , "Simran" , "Gurpreet"]
list(enumerate(list2))
print("This list into enumerate:-" , list(enumerate(list2)))

# This is list of Season
Season = ["Spring" , "Summer" , "Autum" , "Winter"]
list(enumerate(Season))
print("This Season into enumerate:- ", list(enumerate(Season)))

Season = ["Spring" , "Summer" , "Atum" , "Winter"]
list(enumerate(Season , start = 1))
print("The enumerated Season:- ", list(enumerate(Season , start = 1)))

# Syntax of enumerate() is enumerate(iterable , start) where iterable is the collection you want to enumerate and start is the number from which you want to start counting (default is 0).
