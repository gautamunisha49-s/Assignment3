# Ask for a whole number. Using %, == and **, print the remainder when divided by 2, whether it is
# even, whether it is divisible by 5, its last digit, its square and its cube.

num = int(input("Enter a whole number: "))

#  Remainder when divided by 2
rem = num % 2
print("Remainder when divided by 2:", rem)

#  Check if it is even (True or False)
is_even = (num % 2 == 0)
print("Is it even?:", is_even)

#  Check if it is divisible by 5 (True or False)
div_by_5 = (num % 5 == 0)
print("Is it divisible by 5?:", div_by_5)

#  Find the last digit
last_digit = num % 10
print("Last digit:", last_digit)

# Find square and cube
square = num ** 2
cube = num ** 3
print("Square:", square)
print("Cube:", cube)
