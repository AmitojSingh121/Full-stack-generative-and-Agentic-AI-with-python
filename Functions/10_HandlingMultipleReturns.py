def make_chai():
    # return "Here is your masala chai"
    # return is a reserved keyword 
    print("Hi my name is Amtioj Singh")

return_value = make_chai()
print(return_value)

# when you give me nothing it implicitly return me nothing
def make_name():
    print("Amitoj Singh")

return_name = make_name()
print(return_name)

def make_chai():
    return "Here is your masala chai"
    # return is a reserved keyword 
    # print("Hi my name is Amtioj Singh")

result_yeh_ha = make_chai()
print(result_yeh_ha)

# def myfunction():
#     print("Hello World")
# result = myfunction()
# print(result)
    
# def sold_chai():
#     pass

# print(sold_chai)

# I create a new example for sold_chai
def sold_chai():
    # return 120
    print(120)

total = sold_chai()
print(total)

# I create a Early From A Function
def chai_status(cups_left):
    if cups_left == 0:
        return "Sorry Chai is Khatam"
    return "Chai is ready"
    print("chai")

print(chai_status(5))
print(chai_status(0))

def chai_report():
    return 100 , 20 , 10
sold , remaining , _ = chai_report()
print("Sold" , sold)
print("Remaining" , remaining)

