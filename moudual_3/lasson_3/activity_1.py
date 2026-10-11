#Step 1: Define a function calculate_change(paid, price) that subtracts price from paid and returns the result.
def calculate_change(price,paid):
    return paid-price
#Step 2: Set the snack price and print a greeting showing the price and the accepted coin values.
print("=====Welcom to snack food=====")
chips=5
skittles=3
Pringles=100
Goldfish_crackers=10
Chex_Mix=12
#Step 3: Start a while True loop that keeps asking for coins, using continue to reject any coin that isn't 1, 5, 10, or 25.
while True:
    coin= int(input("insert coins:1/5/10/25"))
    if coin!=1 and coin!= 10 and coin!= 25 and coin!= 5:
        continue 
##Step 4: Add every valid coin to a running total and print how much has been inserted so far.

#Step 5: Use break to stop the loop the moment the total reaches or passes the snack price.

#Step 6: Call calculate_change() with the total inserted and the snack price to work out the change.

#Step 7: Use pass when the change is exactly zero, or print the change amount otherwise, then print a purchase summary.