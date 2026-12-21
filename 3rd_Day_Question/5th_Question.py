# Take input from the user
num = int(input("Enter a number: "))

# Check divisibility
if num % 2 == 0 and num % 3 == 0:
    print("This number is divisible by 2 and 3")

elif num % 3 == 0:
    print("This number is only divisible by 3")

else:
    print("This number does not satisfy the given conditions")