print("Number Guessing Game")
print("------------------")

secret_number = 7 # snake_variable which is an integer data type

guess = int(input("Guess a number between 1 and 10: "))

if guess == secret_number:
    print("Congratulations, You guessed it right!")

if guess != secret_number:
    print("Sorry, the number is incorrect")
