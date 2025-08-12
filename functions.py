# prompting the user to enter original price and percentage discount
price = float(input("Enter the original Price:"))
discount_percent = float(input("Enter the percentage discount:"))

# Function to calculate final price after discount
def calculate_discount(price, discount_percent):
  if discount_percent >= 20:
    discount_price = (discount_percent / 100) * price
    final_price = price - discount_price
    return final_price
  else:
    return price
    
# Calling the function
final_price = calculate_discount(price, discount_percent)
# printing the final price
print(f"The final price is: {final_price}")
  
