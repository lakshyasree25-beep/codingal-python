# Write add(a, b), subtract(a, b), multiply(a, b) and divide(a, b).
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b
# Each one should return its answer. Do not print inside the functions.

# ---------- MAIN PROGRAM (given to you) ----------
print("FUNCTION CALCULATOR")

# ---------- PART 2, 3 and 4: input, choose, errors ----------
try:
    print("use all lowercase")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operation = input("Choose (add, subtract, multiply, divide): ")
    if operation == "add":
        print("Result:", add(num1, num2))
    elif operation == "subtract":
        print("Result:", subtract(num1, num2))
    elif operation == "multiply":
        print("Result:", multiply(num1, num2))
    elif operation == "divide":
        print("Result:", divide(num1, num2))
    else:
        print("Unknown operation.")

except ValueError:
    print("Error: Please enter numbers only.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
finally:
    print("Thank you!")
# Put everything below inside a try block:
#   Ask for the first number and the second number. Turn each into a number with float().
#   Ask for the operation: add, subtract, multiply or divide.
#   Use if / elif / else to call the right function and print the result.
#   For any other word, print "Unknown operation."
# Then add:
#   except ValueError: for letters instead of numbers
#   except ZeroDivisionError: for dividing by zero
#   finally: print a thank-you line
