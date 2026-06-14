# Task :
# Take Snacks input
# if it's "cookies" or "samosa" confirm the
# order
# Else , show unavailability
snack = input("Enter your prefered snacks: ").lower()

if snack == "cookies" or snack == "samosa":
    print(f"confirm the order {snack}")
else :
    print("Unavailabilty")

