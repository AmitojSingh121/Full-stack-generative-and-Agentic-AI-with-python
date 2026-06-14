# You run an online tea store 
# If the order amount is more than 300Rs, delivery is free;
# otherwise , it costs 30Rs

# Tasks:
# Input : Order_amount
# Use Ternary Operator to decide fee

Order_amount = int(input("Enter the Order Amount: "))
# Firsty I want to check the type of the order_amount
# Its String Type 
print(f"Order amount :{type(Order_amount)}")

# This is in Ternary Operator
delivery_fees = "Free" if Order_amount > 300 else 30
print(f"Delivery fee is :{delivery_fees}")
    
# Another Example of Ternary Operator
num = 8
x = "Fri" if num == 5 else "Sat" if num == 6 else "Sun" if num == 7 else "Weekly"
print(x)



