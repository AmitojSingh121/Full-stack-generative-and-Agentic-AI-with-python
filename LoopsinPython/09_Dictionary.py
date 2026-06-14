# Dictionaries are used to store data values in key:value pairs.
# Dictionary Items
# Dictionary items are ordered, changeable, and do not allow duplicates.
# Dictionary items are presented in key:value pairs, and can be referred to by using the key name.
# Inside this a dictainary Variable There Are A Lot of KeyValuePairs
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# print(thisdict["brand"])
# id is key and 1 is value 
# users = [
#     {"id": 1 , "total" : 100 , "coupon":"P20" },
#     {"id": 2 , "total" : 200 , "coupon":"F10" },
#     {"id": 3 , "total" : 115 , "coupon":"P50" }
# ]

# # discountray is always created in Curly Braces
# discounts = {
#     "P20":(0.2 , 0),
#     "F10":(0.5 , 0),
#     "P50":(0 , 10)
# }
# for user in users:
#     # percent = 0.2 
#     # fixed = 0
#     # get method allow to get a key
#     percent , fixed = discounts.get(user["coupon"] , (0 , 0))
#     discount = user["total"] * percent + fixed
#     print(f"{user['id']} paid {user['total']} and on next visit discout should be in rupees {discount}")

x = {'type' : 'fruit', 'name' : 'banana'}
print(x)
