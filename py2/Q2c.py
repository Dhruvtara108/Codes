# Input number
num = int(input("Enter a number: "))

print("Distinct prime factors are:", end=" ")

# Loop to check factors
for i in range(2, num + 1):

    # Check if i divides the number
    if num % i == 0:

        # Check if i is prime
        prime = True
        for j in range(2, i):
            if i % j == 0:
                prime = False
                break

        # If i is prime and divides num, print it
        if prime:
            print(i, end=" ")
