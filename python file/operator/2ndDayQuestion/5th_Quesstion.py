# Create an empty list
my_list = []

# Take 10 integer inputs from the user
for i in range(10):
    num = int(input("Enter an integer: "))
    my_list.append(num)

# Create two empty lists
even_list = []
odd_list = []

# Separate even and odd elements
for num in my_list:
    if num % 2 == 0:
        even_list.append(num)
    else:
        odd_list.append(num)

# Display all three lists
print("Original List:", my_list)
print("Even Elements:", even_list)
print("Odd Elements:", odd_list)