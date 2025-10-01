# Loops prompting the user for # of items to add to their transaction, then displays stats and total cost of their transaction.
# 08/18/25
# CSC121 m1Lab1– Review
# Samuel Abling

## Establish variables

#  Old sentinel
#fakeBreak = False

# Store discount to be added if itemTotal >= 10
storeDiscount = 0.05
# Current sales tax
salesTax = 0.075

# Count of items entered on each loop
#itemCount = -1
itemCount = -1
# Total no. of items entered throughout all loops (also gross cost since everything is $1)
itemTotal = 0
# Discount subtracted from itemTotal
discount = 0
# Cost of purchase after discount is applied
netCost = 0
# Tax to be added to purchase
tax = 0
# Price of everything after tax
cost = 0

# (itemTotal - discount(if over ten items) + tax = cost)

## Loop through prompting the user for the number of items to add to their cart
while itemCount != 0:

    # Prompt user for # of items
    itemCount = input('Number of items to add to cart (0 to finish): ')

    # Filter input for only valid integers
    for char in itemCount:
        if char not in '0123456789':
            itemCount = -1
            break #THIS BREAK APPLIES ONLY TO THE FOR LOOP
    itemCount = int(itemCount)

    if itemCount > 0:
        # Calculate and print total
        itemTotal = itemTotal + itemCount
        print(f'Total items in cart: {itemTotal}')


## Calculate and add store discount (if applicable)
if itemTotal < 10:
    netCost = itemTotal
else:
    discount = round((itemTotal * storeDiscount), 2)
    netCost = round((itemTotal - discount), 2)


## Calculate and add sales tax
tax = round((netCost * salesTax), 2)
cost = round((netCost + tax), 2)


## Print results
print(
    '\n'
    f'{'Gross cost:':<15} {itemTotal}\n'
    f'{'Discounts:':<15} {discount}\n'
    f'{'Net cost:':<15} {netCost}\n\n'
    f'{'Tax:':<15} {tax}\n'
    f'{'After tax:':<15} {cost}\n'
    )