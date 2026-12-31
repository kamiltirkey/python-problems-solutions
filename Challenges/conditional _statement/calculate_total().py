
'''
Create a function called calculate_total().

price = 1200
quantity = 3
tax_percentage = 18

Requirements:
1. Calculate subtotal = price × quantity.
2. Calculate tax amount = subtotal × tax percentage / 100.
3. Calculate final amount = subtotal + tax amount.
4. Return the final amount.

'''



def calculate_total(price, quantity, tax_percentage):
    subtotal = price*quantity
    tax_amount = subtotal*tax_percentage/100
    final_amount = subtotal + tax_amount

    return(final_amount)


result = calculate_total(1200,3,18)
print(result)  #output ---->4248.0
