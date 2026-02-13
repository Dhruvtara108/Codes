# Input the main string
main_string = input("Enter the main string: ")

# Input the substring to replace
old_substring = input("Enter the substring to replace: ")

# Input the new substring
new_substring = input("Enter the new substring: ")

# Replace the substring
result = main_string.replace(old_substring, new_substring)

# Display result
print("Updated string:", result)
