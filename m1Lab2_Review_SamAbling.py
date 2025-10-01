# Asks user to input any number from 1 to 20, then generates a multiplication table for that input number.
# 08/20/25
# CSC121 m1Lab2– Review
# Samuel Abling


# Establish variables
fakeBreak = False
number = 0

# Main function loop
while fakeBreak != True:

    # Filter input loop
    while (number < 1) or (number > 20):
        
        # Take input
        number = input("\nEnter number from 1 and 20 to print multiplication table: ")
        
        # Filter input as a number
        for char in number:
            if char not in '0123456789':
                number = 0
                break

        # Filter input range from 1 to 20
        number = int(number)
        if (number < 1) or (number > 20):
            print("ERROR. Only integers from 1 to 20 can be calculated.")
            number = 0

    # Print multiplication table for the input number, multiplying from 1 to 10
    for multiplier in range(1, 11):
        print(
            f'{number} x {multiplier} = {number * multiplier}'
        )
    print('\n')

    # Reset number
    number = 0

    # Check if user wants to run program again
    runAgain = input('Would you like to run again? (yes / no): ')
    while ((runAgain == 'yes') or (runAgain == 'no')) != True:
        runAgain = input('Would you like to run again? (yes / no): ')

    # If users inputs no, break main loop
    if runAgain == 'no':
        fakeBreak = True
        print('\n')