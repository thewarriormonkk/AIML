# FUNCTIONS

# function is a block of code that performs a specific task
'''
Suppose we need to create a program to make a circle and color it. We can create two functions to solve this problem:

    * function to create a circle
    * function to color the shape

Dividing a complex problem into smaller chunks makes our program easy to understand and reuse.
'''

# Creating a Function
def greet():
    print('Hello World!')

# Different part of program
# https://www.programiz.com/sites/default/files/create-function-python.png
# https://storage.googleapis.com/kaggle-media/learn/images/gu0AWhK.png

# When writing a function, pay attention to indentation, which are the spaces at the start of a code line
# In the above code, the print() statement is indented to show it's part of the function body, distinguishing the function's definition from its body

# Calling a Function
greet()
print('Outside Function.')

# Here is how the control of the program flows
# https://www.programiz.com/sites/default/files/working-of-function-python.png

# Function Arguments: inputs given to the function
def greet(name):
    print('Hello', name)

# passing arguments
greet('Ram')

# Example: Add two numbers
def add_numbers(num1, num2):
    sum = num1 + num2
    print(f'Sum: {sum}')

add_numbers(6, 9)

# Flow of above program
# https://www.programiz.com/sites/default/files/function-argument-python.png

# Parameter (placeholder) and Arguments (actual value)
# Parameters are the variables listed inside the parentheses in the function definition
# Arguments are actual values the we pass to the function when we call it
# Above, num1 & num2 are parameters and 6, 9 are arguments

# return Statement
# we return a value from the function using the return statement
# NOTE: The return statement also denotes that the function has ended. Any code after return is not executed
def find_square(num):
    result = num * num
    return result

square = find_square(6)
print(f'Square: {square}')

# Flow of above program
# https://www.programiz.com/sites/default/files/function-return-value-python-updated.png

# pass Statement
# pass statement serves as a placeholder for future code, preventing errors from empty code blocks
def future_function():
    pass

# will execute without any action or error
future_function()

# Library Functions
# Python provides some built-in functions that can be directly used in our program
# Ex: print(), sqrt(), pow()
# These library functions are defined inside the module. And to use them, we must include the module inside our program
# For example, sqrt() is defined inside the math module
import math
sq_root = math.sqrt(25)
power = math.pow(2, 3)
print(sq_root, power)

# User Defined Vs Standard Library Functions
# User-Defined Functions
# These are the functions we create ourselves. They're like our custom tools, designed for specific tasks we have in mind

# Standard Library Functions
# They come built-in with Python, ready to use

# Default Arguments in Functions
# Default arguments are used when no explicit values are passed to these parameters during a function call
def greet(name, message='Hello'):
    print(message, name)

greet('Ram', 'Good Morning')
greet('Rama')

# Using *args and **kwargs in Functions
# to handle an arbitrary number of arguments using special symbols *args and **kwargs
# Using *args allows a function to take any number of positional arguments

# function to sum any number of arguments
def add_all(*numbers):
    return sum(numbers)

# pass any number of arguments
print(add_all(1, 2, 3, 4))

# Using **kwargs allows the function to accept any number of keyword arguments
# function to print keyword arguments
def greet(**words):
    for key, value in words.items():
        print(f'{key}: {value}')

# pass any number of keyword arguments
greet(name='Rama', greeting='Hello')


# Keyword Argument: in this arguments are assigned based on the name of the arguments
def display_info(first_name, last_name):
    print('First Name: ', first_name)
    print('Last Name:', last_name)

display_info(last_name='Albert', first_name='Ziyan')

