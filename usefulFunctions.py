##########################################################################################################################################
# Simple tabular menu
def displayMenu():
    '''
    Prints the menu options.
    '''
    print(
    '\n'
    f'------MENU-------------------------------------------------\n'
    f'1) Option1\n'
    f'2) Option2\n'
    f'3) Option3\n'
    f'4) Option4\n'
    f'0) Exit program\n'
    f'-----------------------------------------------------------'
    )

# Menu Options: Rename the alphanumerical name to describe the option's purpose
# ex: MENU_ONE -> MENU_PRINT_TABLE
MENU_EXIT = '0'
MENU_ONE = '1'
MENU_TWO = '2'
MENU_THREE = '3'
MENU_FOUR = '4'
MENU_OPTIONS = []

MENU_MESSAGE = 'Pick a menu option: '
MENU_ERROR = 'ERROR: Invalid option. Type "menu" to display the menu again.'

def main():
    displayMenu()
    menuChoice = input('Pick a menu option: ')
    menuChoice = menuChoice.lower()

    # If user didn't input a valid menu option, trap them >:)
    while menuChoice not in MENU_OPTIONS:
        print(MENU_ERROR)
        menuChoice = input('Pick a menu option: ')
        while menuChoice == 'menu':
            displayMenu()
            menuChoice = input(MENU_MESSAGE)
##########################################################################################################################################
# Integer checker
def intCheck(item):
    '''
    Checks if the input string can be a positive integer. To be used by while loops and if statments.

    Parameters
    -
    item - STR

    Returns
    -
    FALSE - if item contained any non-digit character
    \n
    TRUE - if item contains only digit characters
    '''
    currChar = 0 # the 'current character'.
    while currChar != len(item):
        char = item[currChar]
        # If the current character isn't a digit, change 'item' into '-1', and end the loop.
        if char not in '0123456789':
            item = '-1'
            currChar = len(item)
        else: # current character is a digit, move to next character
            currChar += 1

    if item == '-1':
        return False
    else:
        return True
##########################################################################################################################################

# Doc string
'''
Desc

Parameters
-

Returns
-

'''