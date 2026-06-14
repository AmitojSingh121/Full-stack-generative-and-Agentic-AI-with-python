# You are building a simple app that registers
# users
# You want to separate concerns getting input , validating it and saving it 
# register_user()
#  get_input()
# validate_input()
# save_to_db()

def get_input():
    print("Getting the Input")

def validate_input():
    print("Validate the Input")

def save_to_db():
    print("Save to DataBase")

def register_user():
    get_input()
    validate_input()
    save_to_db()

register_user()