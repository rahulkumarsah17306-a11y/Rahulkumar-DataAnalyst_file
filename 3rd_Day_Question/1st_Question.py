# Create a list of 20 elements
my_list = [10, 20, 30, 40, 50,
           "Apple", "Mango", "Banana", "Orange", "Grapes",
           60, 70, 80, 90, 100,
           "Red", "Blue", "Green", "Yellow", "Black"]

# Print all elements in square format
for i in my_list:
    print(i, end=" ")
    if my_list.index(i) % 5 == 4:
        print()