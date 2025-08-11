# 1. Define the function
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# 2. Prompt the user for input
original_price = float(input("Enter the original price: "))
discount_percentage = float(input("Enter the discount percentage:"))

# 3. Calculate and print the result
final_price = calculate_discount(original_price, discount_percentage)

if final_price < original_price:
    print(f"Final price after discount: {final_price:.2f}")
else:
    print(f"No discount applied. Price remains: {original_price:.2f}")