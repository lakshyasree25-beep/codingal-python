secret = 12
attempts = 5
guesses = 0

print("Guess a number between 1 and 50")
print("You have 5 guesses")
print("I will give you hints")

while guesses < attempts:
    your = int(input("Enter a number: "))
    guesses = guesses + 1

    if your == secret:
        print("Your guess", your, "is correct!")
        print(secret, "was the secret number")
        break

    else:
        if your > secret:
            hint = your - secret
        else:
            hint = secret - your

        if hint >= 20:
            print("Ice cold!")
        elif hint >= 10:
            print("Cold!")
        elif hint >= 5:
            print("Warm!")
        else:
            print("Hot!")

        remaining = attempts - guesses

        if remaining < 0:
            for i in range(remaining):
                print ("out of guess")

if your == secret:
    print("Game over!")
    print("The secret number was", secret)