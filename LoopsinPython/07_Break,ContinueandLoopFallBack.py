# You want to skip those and stop entirely
# if someone requested a restricted flavor.
# Task:
# skip flavour Out of Stock
# Break if Flavour Discontinued
# This is a list
flavours = ["Ginger" , "Lemon" , "Mint" ,"Out of Stock" , "Discontinued" , "Cardamom"]

for flavour in flavours:
    if flavour == "Out of Stock":
        continue
    elif flavour == "Discontinued":
        break
    
