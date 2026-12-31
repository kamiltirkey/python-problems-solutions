''' 
Create a function called calculate_discount().

Requirements:
1. Accept price and discount_percentage.
2. Calculate the discount amount.
3. Return the final price after discount.
4. Call the function and print the result.
'''


def discount_price(price, discount_percetange):
    discount = price*discount_percetange/100
    final_price = price-discount

    return(final_price)

result = discount_price(1000, 20)

print(result)   #output -->800.0
