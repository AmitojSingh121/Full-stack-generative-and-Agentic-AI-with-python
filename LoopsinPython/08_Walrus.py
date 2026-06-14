# value = 3  
# remainder  = value%15 
# # This is modulus operator

# if remainder:
#     print(f" Not Divisible, remainder is {remainder}") 

# value = 13
# if (remainder := value % 5):
#     print(f" Not Divisible, remainder is {remainder}")

# This is the another Example of Walrus Operator


value = 20
if (remainder := value % 5):
        # value % 5 it is value 
        print(f"Not Divisible, remainder is {remainder}")
else:
    print(f" Divisible, remainder is {remainder}")


# This is the another Example of Walrus Opeartor 
# available_sizes = ["Small" , "Medium" , "Large"]
# if (requested_size := "Medium") in available_sizes:
#     print(f"Requested size {requested_size} is available")
# else:
#      print(f"Requested Size {requested_size} is not available")

# if (requested_size := "Extra Large") in available_sizes:
#     print(f"Serving {requested_size} chai")

# available_sizes = ["Small" , "Medium" , "Large"]
# if(requested_size := input("Enter the size of chai you want: ")) in available_sizes:
#     print(f"Requested size {requested_size} is available")
# else:
#      print(f"Requested Size {requested_size} is not available")

# We Create a new Example 
# flavors = ["masala" , "Ginger" , "Lemon", "Mint"]
# print("Available Flavour", flavors)

# while (flavour := input("Choose Your Flavour")) not in flavors:
#       print(f"Sorry {flavour} is not available")
# print(f"You Choose {flavour} chai")

# Game Example
Game = ["Cricket" , "BaseBall" , "Hockey" , "BasketBall"]
print("Games", Game)
while (Game := input("Choose Your Game:")) not in Game:
    print(f"Sorry {Game} is not available")
print(f"You Choose {Game} ")

