print("This is Tshepang's calculator")
# We are going to Add, Subract, Multiply and Divide two numbers.

# Step 1: Ask the user to input the first number!
# We are going to use 'float()' for our numbers can have decimals!
num1= float(input("Enter the first number: "))

# Step 2: Ask the user to input the seconde number!
# Same trick here-using 'float()' for decimals too!
num2= float(input("Enter the seconde number: "))

# Step 3: Time to do some math! Let us compute the sum, difference, product, and quotient.

# Add the two numbers.
sum_results = num1 + num2
ubtract the second number from the first (Negative vibes, but necessary! )  # type: ignore
difference_result = num1 - num2

#Multiply the two numbers (More bang for your buck! 💥) ✖️
product_result = num1 * num2
# num1 * num2

# Divide the first number by the second (Be careful with zero here, no math disasters! ) 
# We'll assume the user is being responsible and not dividing by zero for now!
quotient_result = num1 / num2

# Step 4: Show the user what we got!  Time for the big reveal! 🎉
print(f"Results of your two numbers:")
print(f"Sum: {sum_results}")  
print(f"Difference: {difference_result}")  
print(f"Product: {product_result}")
print(f"Quotient: {quotient_result}")