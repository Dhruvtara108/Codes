# Input a single alphabet
ch = input("Enter an alphabet: ")

# Convert to opposite case
if ch.islower():
    print("Opposite case:", ch.upper())
elif ch.isupper():
    print("Opposite case:", ch.lower())
else:
    print("Invalid input! Please enter an alphabet only.")
