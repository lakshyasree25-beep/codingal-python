import random
import math

lucky = random.randint(1, 10)
print("Your lucky number is:", lucky)

activities = ["Play a game", "Read", "Draw something"]
activity = random.choice(activities)
print("Random activity for today:", activity)

secret = random.randint(1, 5)

print("Guess the secret number from 1 to 5!")

while True:
    guess = input("Enter your guess: ")

    if guess.isdigit():
        guess = int(guess)

        if guess == secret:
            print("Correct! You guessed the number!")
            break
        else:
            print("Wrong guess. Try again!")
    else:
        print("Please enter a number!")

number = float(input("Enter a decimal number: "))

print("Ceiling value:", math.ceil(number))
print("Floor value:", math.floor(number))

x = 10
y = -5

print("Copy sign result:", math.copysign(x, y))

negative = int(input("Enter a negative number: "))

print("Absolute value:", math.fabs(negative))

num1 = int(input("Enter first number for GCD: "))
num2 = int(input("Enter second number for GCD: "))

print("GCD is:", math.gcd(num1, num2))

print("SUMMARY")
print("Lucky Number:", lucky)
print("Random Activity:", activity)
print("Secret Number:", secret)
