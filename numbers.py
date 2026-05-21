# Take input from the user
number = int(input("Enter a number: "))

# Initialize a counter variable to 0
count = 0

# Store the original number to display it later
original_number = number

# Handle the special case for the number 0
if number == 0:
    count = 1
else:
    # Use a while loop to count digits
    while number > 0:
        number = number // 10  # Integer division removes the last digit
        count += 1             # Increase the count by 1

# Print the result
print(f"The number {original_number} has {count} digit(s).")
