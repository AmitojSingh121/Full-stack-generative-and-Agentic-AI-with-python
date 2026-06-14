# This is the Alternate Case
seat_type = input("Enter seat type (Sleeper/AC/General/Luxury :)").lower()

match seat_type:
    case "sleeper":
        print("Sleeper-No AC , beds Available")
    case "ac":
        print("AC Available")
    case "general":
        print("General for Human Being")
    case "Luxury":
        print("Luxury premium seats with meal")
    case _:
        print("Invalid Seat Type")

    

