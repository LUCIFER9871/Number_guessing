import art
print(art.art1)
import random
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
level=input("Choose a difficulty. Type 'easy or 'hard':'")
Comp_num=random.randint(1,100)

if level == 'easy':
    print("You have 10 attempts remaining to guess the number.")
    attempt = 10
    while attempt != 0:
        attempt -= 1
        guess_number = int(input("Make a guess: "))
        if guess_number < Comp_num:
            print("Too low.")
            print('Guess again.')
            #attempt -= 1
            print(f"You have {attempt} attempts remaining to guess the number")
        elif guess_number > Comp_num:
            print("Too high")
            print("Guess again.")
            print(f"You have {attempt} attempts remaining to guess the number")
        elif guess_number == Comp_num:
            print(f"You got it! The answer was {guess_number}")

    print("You've run out of guesses. Refresh the page to run again.")
elif level =='hard':
    print('You have 5 attempts remaining to guess the number.')
    attempt=5
    while attempt != 0:
        attempt -= 1
        guess_number = int(input("Make a guess: "))
        if guess_number < Comp_num:
            print("Too low.")
            print('Guess again.')
            #attempt -= 1
            print(f"You have {attempt} attempts remaining to guess the number")
        elif guess_number > Comp_num:
            print("Too high")
            print("Guess again.")
            print(f"You have {attempt} attempts remaining to guess the number")
        elif guess_number == Comp_num:
            print(f"You got it! The answer was {guess_number}")
    print("You've run out of guesses. Refresh the page to run again.")
else:
    print("Invalid Input")





