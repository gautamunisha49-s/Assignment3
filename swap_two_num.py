# Ask for two numbers, print them, swap them in one line with a, b = b, a, 
# and print them again. Bonus: swap them using a third variable too.

num1 = input("Enter first number:")
num2 = input("Enter second number:")

print("Before swap:", "num1=", num1, "num2=", num2)

num1 = num2
num2 = num1

print("After swap:", "num1=", num1, "num2=", num2)