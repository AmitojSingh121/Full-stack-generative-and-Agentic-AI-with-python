# Types of function
# pure vs impure 
# Recursive Function
# Lambdas(Anonymous Function)

def pure_chai(cups):
    return cups * 10
total_chai = 0

# impure function
# not recommended to use 
# cups is an arguments
def impure_chai(cups):
    global total_chai
    total_chai += cups

# Recursive Function
# The word Recursive come from the word Recursion and 
# Recursion means call the function again and again
# def pour_chai(n):
#     if n == 0:
#         return"All Cups Poured"
#     return pour_chai(n-1)

# print(pour_chai(3))

# This Another Example 
# This is all are lists
# chai_types = ["light" , "kadak" , "ginger" , "kadak"]
# # In this case we write something like that this is lamada function
# # and other one which I use is a Iterate the function
# strong_chai = list(filter(lambda chai: chai != "kadak" , chai_types))
# print(strong_chai)

# Another Example 
def allstudents(a , b):
    if a > b:
        return "No"
    elif a < b:
        return "Yes"
    else :
        return "All the Conditions Are Terminate"
    
allstudents(20 , 30)

# student = ["Amitoj" , "Rahul" , "Amrita" , "Rahul"]
# All_Students = list(filter(lambda allstudents: allstudents!= "Rahul" , student ))
# print(All_Students)

# Another Example from w3School
# def myfunc(n):
#   return lambda a : a * n

# mytripler = myfunc(3)

# print(mytripler(11))

def myfunc(n):
    # 11 * 3 = 33
    # a = 3
    # n = 11
    return lambda a : a * n 
myreturnfunc = myfunc(3)
print(myreturnfunc(11))

# Another Example is that
