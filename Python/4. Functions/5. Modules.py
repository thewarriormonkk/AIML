# MODULES

'''
As our program grows bigger, it may contain many lines of code. 
Instead of putting everything in a single file, we can use modules to separate codes in separate files as per their functionality. 
This makes our code organized and easier to maintain.

Module is a file that contains code to perform a specific task. 
A module may contain variables, functions, classes etc.
'''

# Python module: see example.py file
# Here, we have defined a function add() inside a module named module_example

# We can import the definitions inside a module to another module or the interactive interpreter in Python
import module_example

'''
Above line does not import the names of the functions defined in module_example directly in the current symbol table. 
It only imports the module name module_example there.

Using the module name we can access the function using the dot . operator
'''

print(module_example.add(4, 5))

# Python has tons of standard modules
# Standard modules can be imported the same way as we import our user-defined modules
import math

# use math.pi to get value of pi
print('Pi: ', math.pi)

# import with Renaming
import math as m
print(m.pi) # name math is not recognized in our scope. Hence, math.pi is invalid, and m.pi is the correct implementation

# import all names (definitions)
from math import *
print('Value of pi is', pi)
print('Value of e is', e)

'''
Above, we have imported all the definitions from the math module
This includes all names visible in our scope except those beginning with an underscore(private definitions)

Importing everything with the asterisk (*) symbol is not a good programming practice
This can lead to duplicate definitions for an identifier
It also hampers the readability of our code
'''

# dir() built-in function
# In Python, we can use the dir() function to list all the function names in a module
# For example, earlier we have defined a function add() in the module module_example
# We can use dir in module_example module in the following way: 
print(dir(module_example))

# In above output, we can see a sorted list of names (along with add) 
# All other names that begin with an underscore are default Python attributes associated with the module (not user-defined)

# For example, the __name__ attribute contains the name of the module
import module_example
print(module_example.__name__)

# All the names defined in our current namespace can be found out using the dir() function without any arguments
a = 1
b = 'Hello'
import math

print(dir())
