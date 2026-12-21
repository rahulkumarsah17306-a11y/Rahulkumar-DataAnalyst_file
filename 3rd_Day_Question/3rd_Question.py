# Create an empty list
my_list = []

# Take 10 inputs from the user
for i in range(10):
    num = int(input("Enter a number: "))
    my_list.append(num)

# Create two empty lists
even_list = []
odd_list = []

# Divide the list into even and odd numbers
for num in my_list:
    if num % 2 == 0:
        even_list.append(num)
    else:
        odd_list.append(num)

# Print the lists
print("Original List:", my_list)
print("Even List:", even_list)
print("Odd List:", odd_list)