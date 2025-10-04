# Decimal to Binary Conversion

# Take input from the user
decimal = int(input("Enter a decimal number: "))

# Convert decimal to binary
binary = bin(decimal).replace("0b", "")

# Display the result
print("The binary value is:", binary)
