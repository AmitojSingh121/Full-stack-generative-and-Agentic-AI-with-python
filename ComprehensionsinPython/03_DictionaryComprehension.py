tea_prices_inr = {
    "Masala Chai": 40,
    "Green Tea": 50,
    "Lemon Tea": 200
}

tea_prices_usd = {tea:price / 80 for tea , price in tea_prices_inr.items()}
print(tea_prices_usd)

# AnotherExample 
AllStudents = {
    "1st StudentsMarks" : 444,
    "2nd StudentsMarks" : 500,  
    "3rd StudentsMarks" : 350
}

Students_Percentage = {students:marks/500 * 100 for students , marks in AllStudents.items()}
print(Students_Percentage)

# Another Example 
Sugar = {
    "Brown sugar": 50,
    "White Sugar": 30,
}

SugarStatus = {status:price / 80 * 50 for status , price in Sugar.items()}
print(SugarStatus)
