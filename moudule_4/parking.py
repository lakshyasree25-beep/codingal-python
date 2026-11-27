def calculate_change(paid, price):
    return paid - price

price = 30
print("pay", price)
print("pay with 1, 5, 10, 25")
 
total = 0
coin_count = 0  # Changed variable name to avoid confusion with functions
 
while True:
    coin = int(input("put in a coin "))
 
    # Simplified check using 'not in'
    if coin not in (1, 5, 10, 25):
        print("NO")
        continue
 
    total += coin
    coin_count += 1
    print("Inserted", coin, "Total", total)  # Added missing comma
 
    if total >= price:
        print("Enough")
        break
 
# Call the function properly using the unique function name
change_given = calculate_change(total, price)
 
if change_given == 0:
    pass
else:
    print("change:", change_given)
 
print("Ticket Price:", price)
print("Coins Inserted:", coin_count)
print("Total Paid:", total)
print("Change Given:", change_given)