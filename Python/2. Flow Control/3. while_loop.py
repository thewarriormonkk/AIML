#  while LOOP

'''
while condition:
    # Run this block of code
'''

# Read the above code as: while the condition is True, run this block of code
# This means the loop only stops when condition evaluates to False
# If condition never evaluates to False, the loop never stops running, creating an infinite loop

# Infinite while Loop
# number = float(input('Enter a number: '))
# while number > 0.0:
#     print(number)


# Finite while Loop
number = float(input("Enter a number: "))

while number >= 0.0:
    print(number)

    number = float(input('Enter a number again: '))


# Example: Print Numbers from 1 to n
n = 11
i = 1

while i < n:
    print(i)
    i += 1

# If we are iterating a loop a certain number of times (like n times), it's easier to perform such tasks using a for loop

# Example: Sum numbers until user enters Zero
number = float(input("Enter a number (0 to stop): "))
sum = 0

while number != 0.0:
    sum = sum + number
    number = float(input("Enter a number again (0 to stop): "))

print(f'Sum: {sum}')


# Example: Sum of Only Positive Numbers
sum = 0

while True:
    number = float(input('Enter a number (0 to terminate): '))

    if number < 0.0:
        continue
    if number == 0.0:
        break
    sum = sum + number

print(f'Sum is: {sum}')



# pass STATEMENT
# pass is a null statement and it does nothing when executed
# Python uses indentation to define a block of code (such as the body of if, for, while etc.). These blocks cannot be empty, For example
''' for i in range(1, 5):
    # Run this code '''
# If we run above code, will get IndentationError because Python expects at least one indented statement after the colon :
# comments are not considered statements and are completely ignored by the Python interpreter
# In such cases, we can use pass as a placeholder

is_valid = True
if is_valid:
    pass
else:
    print('Login Invalid. Redirect to form.')


# Generally, a pass statement is used when we're unsure what code to write in a block yet
# It lets us define the structure of our program first and fill in the implementation later
# This becomes even more useful when we start working with functions and classes
def calculate_token():
    pass     

# We can use the ellipsis (...) or any other literal instead of pass as the placeholder, but it's not standard practice
def calculate_token():
    ...