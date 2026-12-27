# Global Keyword

# global keyword allows us to modify the variable outside of the current scope
# used to create a global variable and make changes to the variable in a local context

# access and modify global variable
c = 1 # global variable

def func():
    print(c)

func() # output: 1 ,
# above, we have accessed a global variable from the inside of a function
# if we try to modify the global variable from inside a function as:
c = 1

def add():
    c = c + 1
    print(c)
# add()   # will get -> UnboundLocalError: local variable 'c' referenced before assignment

# above error bcz: we can only access the global variable but cannot modify it from inside the function
# to modify it inside function we need to use global keyword

# Example: Changing Global Variable From Inside a Function using global
c = 1

def add():
    global c
    c = c + 2

    print(c)

add()


# Rules of global Keyword
'''
* When we create a variable inside a function, it is local by default
* When we define a variable outside of a function, it is global by default. We don't have to use the global keyword
* We use the global keyword to modify (write to) a global variable inside a function
* Use of the global keyword outside a function has no effect
'''