def calculate_change(paid,price):
    change= paid - price
    return change
ticket_price=30
print ("we let you use 1,5,10,25 coins")

total_inserted = 0
coins_inserted = 0
 
while True:
    coin = int(input("Insert a coin (1, 5, 10, or 25): "))
