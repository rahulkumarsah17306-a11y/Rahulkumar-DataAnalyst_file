# Take amount from the user
amount = float(input("Enter the amount: "))

# Calculate discount
if amount < 1000:
    discount = amount * 5 / 100

elif amount < 2000:
    discount = amount * 10 / 100

elif amount < 45000:
    discount = amount * 15 / 100

else:
    discount = amount * 20 / 100

# Calculate final amount
final_amount = amount - discount

# Display result
print("Total Amount:", amount)
print("Discount:", discount)
print("Final Amount:", final_amount)