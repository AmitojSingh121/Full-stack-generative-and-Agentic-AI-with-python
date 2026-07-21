def update_order():
    chai_type = "Elichi"
    def Kitchen():
        # nonlocal chai_type
        chai_type = "Kesar"
    Kitchen()
    print("After Kitchen Updates", chai_type)
update_order()

# 2nd Example 

def update_student():
    student_type = "Good Students"
    def School():
        nonlocal student_type
        student_type = "Bad Students"
    School()
    print("After School Updates", student_type)

update_student()

# 3rd Example is like that
# 2nd Example 
chai_type = "Elichi"
chai_type = "Ginger"


def update_order():
    def Kitchen():
        # so that's why people use global keyword not more.
        # global chai_type
        chai_type = "Kesar" 
    Kitchen()
    print("After Kitchen Updates", chai_type)
update_order()

# 2nd Example 
def outer():
    x = 10
    def inner():
        # This give error because x is not defined in the inner function, so we need to use the nonlocal keyword to access the variable from the outer function.
        nonlocal x
        x = 20
    inner()
outer()












