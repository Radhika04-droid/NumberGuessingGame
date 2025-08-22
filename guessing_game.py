import random


print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 to 50.")

# picks the number between 1 to 50
number_to_guess =random.randint(1,50)
attempts=0

while True:
 try:
    # Ask for input to user
    Guess=int(input("Enter your Guess "))
    attempts+=1
    
    if Guess < number_to_guess:
        print("TO low!😞 Try again.")
    elif Guess > number_to_guess:
        print("To high!😞 Try again.")
    else:
        print(f"congratulations!🎉😊 You guessed it in {attempts} tries")
        # Exit the loop if guesses correctly
        break
    
 except ValueError:
        print("Please enter a valid number.") 
    
    
   