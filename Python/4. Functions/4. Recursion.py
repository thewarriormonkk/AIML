# RECURSION

# Recursion is the process of defining something in terms of itself
# A physical world example would be to place two parallel mirrors facing each other. Any object in between them would be reflected recursively

# Recursive Function
# we know that a function can call other functions. It is even possible for the function to call itself. 
# These types of construct are termed as recursive functions

# https://www.programiz.com/sites/default/files/python-recursion-function.png

# Example of a recursive function to find the factorial of an integer
# Factorial of a number is the product of all the integers from 1 to that number. 
# For example, the factorial of 6 (denoted as 6!) is 1*2*3*4*5*6 = 720
def factorial(num):
    if num <= 1:
        return 1

    return num * factorial(num-1)

print(factorial(3))

# step-by-step process of what is going on above internally
# https://www.programiz.com/sites/default/files/python-factorial-function.png


'''
Our recursion ends when the number reduces to 1. This is called the base condition.

Every recursive function must have a base condition that stops the recursion or else the function calls itself infinitely.

The Python interpreter limits the depths of recursion to help avoid infinite recursions, resulting in stack overflows.

By default, the maximum depth of recursion is 1000. If the limit is crossed, it results in RecursionError. For Example, below

def recursor():
    recursor()
recursor()

Above will give: RecursionError: maximum recursion depth exceeded
'''

# Advantages of Recursion
'''
* Recursive functions make the code look clean and elegant.
* A complex task can be broken down into simpler sub-problems using recursion.
* Sequence generation is easier with recursion than using some nested iteration
'''

# Disadvantages of Recursion
'''
* Sometimes the logic behind recursion is hard to follow through.
* Recursive calls are expensive (inefficient) as they take up a lot of memory and time.
* Recursive functions are hard to debug.
'''