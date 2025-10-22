import random

secret_number = random.randint(1,100)

guess_number = int(input("Enter the number you guessed : "))

attempts = 0
max_attempts = 7

while True:
    if guess_number == secret_number:
        print("You guessed the correct number !!")
        break
    elif guess_number < secret_number:
        print("Smaller than the guessed number")
    else:
        print("Larger than the guessed number")

    attempts += 1

    if attempts == max_attempts:
        print("Reached Max attempts. Try Again")
        break

    guess_number = int(input("Enter the number you guessed : "))
