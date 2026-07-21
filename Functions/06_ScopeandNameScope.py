# def serve_chai():
#     # This is a variable which is chai_type
#     chai_type = "Masala" 
#     # local scope
#     print(f"Inside the function {chai_type}")

# chai_type = "Lemon"
# serve_chai()
# print(f"Outside the Function {chai_type}")


#  Nesting Function
# def chai_counter():
#     chai_order = "lemon"
#     dosa_order = "Tadka Dosa"
#     # Enclosing Scope
#     # This is 1st Function
#     def print_order():
#         chai_order = "Ginger"
#         print("Inner" , chai_order)
#     print_order()

#     # 2nd Function I create 
#     def print_dosa():
#         dosa_order = "Masala Dosa"
#         print("Inner Dosa" , dosa_order)
#     print_dosa()
#     print("Outer:" , chai_order)



# # again I create same example
# def chai_counter():
#     #  Enclosing Scope
#      chai_order = "Lemon" 
#      def print_order():
#           chai_order = "Ginger"
#           print("Inner", chai_order)
#      print_order()
#      print("Outer:", chai_order)

# chai_order = "Tulsi"
# chai_counter()
# print("Outer:", chai_order)


def GoodStudent():
     student_name = "John"

     def Weakstudent():
          student_name = "Doe"
          print("WeakStudent", student_name)
     Weakstudent()

     
     return student_name
print("GoodStudent:", GoodStudent())     