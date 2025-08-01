# Program to find the square root of a number

# Get input from the user
number = float(input("Enter a number: "))

# Check if the number is non-negative
if number >= 0:
    # Calculate the square root
    square_root = number ** 0.5
    print(f"The square root of {number} is {square_root}")
else:
    print("Sorry, square root of a negative number is not defined in real numbers.")