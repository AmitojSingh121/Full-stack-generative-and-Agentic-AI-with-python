# you sell different chai_sizes 
# Instead of writing formulas creating a function
# Task
# write calculate_bill(cups , price_per_cup)
# Return total bill
# Use this function for multiple order

def calculate_bill(cups , price_per_cup):
    return cups * price_per_cup

calculate_bill(3 , 15)

print("Order for Table 2 " , calculate_bill(2 , 50))
