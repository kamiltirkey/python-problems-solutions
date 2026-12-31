
''' 
Create a function called calculate_discount().

Requirements:
1. Accept price and discount_percentage.
2. Calculate the discount amount.
3. Return the final price after discount.
4. Call the function and print the result.
'''



def discount_price(a,b):
    discount = a*b/100
    return ( discount)


price = discount_price(1000,10)
final_price = 1000 - price

print(final_price)     #output--->900.0
