import random
secret_number = random.randint(1 , 100)
print(secret_number)
print("🎮 Welcome to the Number Guessing Game! 🎮")
print("Maine 1 se 100  beech ek number socha hai. Try to guess it!")

while True:
    user_guess = int(input("Enter Your Guess:"))

    if user_guess < secret_number:
        print("Too Low! Try Again.")

    elif user_guess > secret_number:
        print("Too High! Try Again.")
    
    else:
        print(f"Congratulation! Apne Bilkul Sahi Guess Kiya. Number {secret_number} tha.")
        break



