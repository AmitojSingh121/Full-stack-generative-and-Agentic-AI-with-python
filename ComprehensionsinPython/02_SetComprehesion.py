# this ie the example of sets
fav_chai = [
    "Masala" , "Lemon" , "Elachi" 
    "Masala" , "LemonTea"
]

unique_chai = {chai for chai in fav_chai}
print(unique_chai)

# dictoinary exmaple 
recipes = {
                        # This is the ingrediends in list
    "Masala Chai": ["ginger" , "cardamom" , "clove"],
    "Elachi Chai": [ "cardamom" , "milk"],
    "spicy_chai":["ginger" , "black papper" , "clove"]
}

unique_spices = {spices for ingredients in recipes.values() for spices in ingredients}
print(unique_spices) 

Students = {
        "Good Students":["Amitoj" , "Rahul" , "Yogesh"],
        "Bad Students":["James" , "Manav" , "Ankur"],
}

# Use distinct names: 'group' for lists, 'student' for individual names
unique_students = {student for group in Students.values() for student in group}

print(unique_students)
