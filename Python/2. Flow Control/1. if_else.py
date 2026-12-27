# IF ELSE STATEMENT
# if statement allows us to run or skip a block of code based on a specified condition
# This enables us to create programs that respond differently depending on the situation
# For example, a gambling website should grant access to its content only if the user's age is 18 or above

# if statement
age = int(input('Enter your age: '))

# age >= 18 is a boolean expression
if age >= 18:
    print('Grant access to the website.')

print('Program Ended!')


# Indentation in Python
# Python uses indentation to define a block of code, such as the body of an if statement or function

# Above code without indendation
# age = int(input("Enter your name: "))
# if age >= 18:
# print("Access Granted")
# print("Program Complete")

'''
Here, Python treats the if statement as having an empty body because the code immediately after it is not indented. 
That's the reason for the error.

to put multiple lines of code inside the body of the if statement, should maintain the same indentation level
'''

# if else statement
'''
if statement can have an optional else clause, which is executed when the condition in the if statement evaluates to False
This enables us to run two different blocks of code depending on whether the condition is True or False

The else clause catches everything that doesn't match the previous conditions
'''

age = int(input("Enter your age: "))

if age >= 18:
    print("Access Granted.")
else:
    print("Access Denied!")



# Example: Authenticate User Logic
# username & password stored in db
username_db = 'admin'
password_db = 'abc@123'

# username and password entered by user
username = input("Enter your username: ")
password = input("Enter your password: ")

# check if username and password entered by user matches db's
if (username == username_db) and (password == password_db):
    print(f'Welcome Back {username_db}.')
else:
    print('Incorrect Credentials!!')



# if elif else statement
# if...else statement is used to execute a block of code among two alternatives
# if we need to make a choice between more than two alternatives, we can use the if...elif...else statement

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age!")
elif age >= 18:
    print("Access Granted.")
else:
    print("Access Denied!!")

# if statement can have multiple elif statements but only one else clause at the end. Also, using else after elif is not mandatory

# Nested if
age = int(input("Enter your age again: "))

if age < 18:
    if age < 0:
        print("Invalid Age!")
    else:
        print("Deny Access.")
else:
    print("Access Granted.")

# Shorthand if else
age = 12
status = 'Adult' if age >= 18 else 'Minor'
print(status)

# Example: Largest of 3 Numbers
num1 = int(input('Enter 1st Number: '))
num2 = int(input('Enter 2nd Number: '))
num3 = int(input('Enter 3rd Number: '))

if (num1 > num2) and (num1 > num3):
    print(num1)
elif (num2 > num1) and (num2 > num3):
    print(num2)
else:
    print(num3)

