amount = float(input("Enter purchase amount: "))
if amount >= 5000:
    discount = amount * .12
elif amount >= 3000:
    discount = amount * .10
else:
    discount = 0

print(f"Discount: {discount}")
print(f"Total amount to pay: {amount - discount}")