import random
import math 
LLLLLL=random.randint(1,10)
print(LLLLLL)
Fun=(" Play hang man, Play snail, Read")
random_activity = random.choice
print("activity is", random_activity)
print("number gessing game (yay!)")
print("guess from 1,5")
secret_number = random.randint(1,5)
while True:
    guess= input("enter guess")
    if guess==secret_number:
        print("!!!! you got it !!!!")
        break
    else:
        print("Wrong")