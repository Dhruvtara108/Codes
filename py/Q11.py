# Input a 3-digit number
num = int(input("Enter a 3-digit number: "))

# Reverse the number using operators only
hundreds = num // 100
tens = (num // 10) % 10
units = num % 10

reverse_num = units * 100 + tens * 10 + hundreds

# Check palindrome
if num == reverse_num:
    print(num, "is a palindrome number.")
else:
    print(num, "is NOT a palindrome number.")
