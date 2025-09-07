#lets define the function, first
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# prompt user to input the item's price and discount percent
price = float(input("Enter the original price of item: "))
discount_percent = float(input("Enter the item's discount percentage: "))

# next, call the function
final_price = calculate_discount(price, discount_percent)

# and finally, results
if discount_percent >= 20:
    print(f"Discount applied! Final price: {final_price}")
else:
    print(f"No discount applied. Final price: {final_price}")
