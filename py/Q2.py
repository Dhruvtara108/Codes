# Input a 3-digit integer number
num = int(input("Enter a 3-digit number: "))

# Extract digits using operators only
hundreds = num // 100            # first digit
tens = (num // 10) % 10          # middle digit
units = num % 10                 # last digit

# Reverse number
reverse_num = units * 100 + tens * 10 + hundreds

# Display result
print("Reversed number:", reverse_num)
