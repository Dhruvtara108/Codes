# Input decimal number
num = int(input("Enter a decimal number: "))

# Menu
print("\n1) Convert to Binary")
print("2) Convert to Octal")
print("3) Convert to Hexadecimal")

choice = int(input("\nEnter your choice (1-3): "))

# Switch-case using match
match choice:
    case 1:
        print("Binary:", bin(num)[2:])
    case 2:
        print("Octal:", oct(num)[2:])
    case 3:
        print("Hexadecimal:", hex(num)[2:].upper())
    case _:
        print("Invalid choice! Enter 1, 2 or 3.")
