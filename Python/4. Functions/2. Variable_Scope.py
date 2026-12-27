# VARIABLE SCOPE

# A variable scope specifies the region where we can access a variable

'''
Based on the scope, we can classify Python variables into three types:
    1. Local Variables
    2. Global Variables
    3. Nonlocal Variables
'''

# Local Variables
# When we declare variables inside a function, these variables will have a local scope (within the function) 
# We cannot access them outside the function
def greet():
    # local variable
    message = 'Hello'

    print('Local', message)

greet()
# print(message) # will give error: NameError: name 'message' is not defined
# Above, message variable is local to the greet() function, so it can only be accessed within the function

# Global Variables
# a variable declared outside of the function or in global scope is known as a global variable
# a global variable can be accessed inside or outside of the function

# global variable 
message = 'Hello!'

def greet():
    # local variable
    print('Local', message)

greet()
print('Global', message)

# Now, message will be accessible from any scope (region) of the program

# Nonlocal Variables
'''
the nonlocal keyword is used within nested functions to indicate that a variable is not local to the inner function, but rather belongs to an enclosing function's scope
This allows us to modify a variable from the outer function within the nested function, while still keeping it distinct from global variables
'''

# outside function
def outer():
    message = 'local'

    # nested function
    def inner():

        # nonlocal variable
        nonlocal message

        message = 'nonlocal'
        print('inner', message)

    inner()
    print('outer', message)

outer()

# NOTE: If we change the value of a nonlocal variable, the changes appear in the local variable

# Without nonlocal
def outer():
    count = 0

    def inner():
        count = 10      # creates a NEW local variable
        print("inner:", count)

    inner()
    print("outer:", count)

outer()
# inner: 10
# outer: 0   <- unchanged

# With nonlocal
def outer():
    count = 0

    def inner():
        nonlocal count  # use outer's count
        count = 10
        print("inner:", count)

    inner()
    print("outer:", count)

outer()
# inner: 10
# outer: 10  <- changed