student_type = "Good Students"

def update_student():
    def School():
        # if I use the non local keyword here, it will throw an error because student_type is a global variable, not a nonlocal variable.
        # but when we change the global keyword into non-local, it will throw an error because student_type is a global variable, not a nonlocal variable.
        global student_type
        student_type = "Bad Students"
    School()

update_student()
print("After School Updates", student_type)

# 2nd Example 
x = 10
def outer():
    def inner():
        # This give error because x is not defined in the inner function, so we need to use the nonlocal keyword to access the variable from the outer function.
        # global x
        x = 20
    inner()
outer()
print("After inner Updates", x)

