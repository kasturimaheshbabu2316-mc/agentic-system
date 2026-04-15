# 1. Ask the user for input
numbers = input("Enter numbers separated by spaces (e.g., 1 2 3 4 5 6): ")

# 2. Convert the inputted string into a list of integers
# .split() separates the string by spaces, and int() converts each piece to a number
input_list = [int(num) for num in numbers.split()]

# 3. Loop through the list and print the even numbers
for num in input_list:
    if num % 2 == 0:
        print(num, end=" ")
