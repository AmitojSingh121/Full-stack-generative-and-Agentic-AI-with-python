# Combine Value 
# It is with pipe character and we say with or operator
day = 7
match day:
  case 1 | 2 | 3 | 4 | 5:
    print("Today is a weekday")
  case 6 | 7:
    print("I love weekends!")

# if statement as Guards
month = 8
day = 7
match day:
  case 1 | 2 | 3 | 4 | 5 if month == 4:
    print("A weekday in April")
  case 1 | 2 | 3 | 4 | 5 if month == 5:
    print("A weekday in May")
  case 1 | 2 | 4 | 7 if month == 6:
    print("A weekday in June")
  case _:
    print("A week are invalid")

