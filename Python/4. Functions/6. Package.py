# PACKAGE

# In Python, a module is a single .py file containing code, while a package is a directory (folder) containing multiple modules and subpackages
# Technically, all packages are considered a special type of module, though not all modules are packages

# A package is a container that contains various functions to perform specific tasks. 
# For example, the math package includes the sqrt() function to perform the square root of a number

'''
While working on big projects, we have to deal with a large amount of code, and writing everything together in the same file will make our code look messy. 
Instead, we can separate our code into multiple files by keeping the related code together in packages.

Now, we can use the package whenever we need it in our projects. This way we can also reuse our code.
'''

# Package Model Structure in Python Programming
# Suppose we are developing a game. One possible organization of packages and modules could be as shown in the figure below
# https://www.programiz.com/sites/default/files/packages-in-python.png

# NOTE: A directory must contain a file named __init__.py in order for Python to consider it as a package. This file can be left empty but we generally place the initialization code for that package in this file

# Importing module from a package
# if we want to import the start module in the above example, it can be done as follows:
''' 
import Game.Level.start

if this module contains a function named select_difficulty(), we must use the full name to reference it

Game.Level.start.select_difficulty(2)

Import without Package Prefix
from Game.Level import start

We can now call the function simply as follows:
start.select_difficulty(2)

Import Required Functionality Only
from Game.Level.start import select_difficulty

now we can directly call this fuction
select_difficulty(2)

Although easier, this method is not recommended. Using the full namespace avoids confusion and prevents two same identifier names from colliding.

While importing packages, Python looks in the list of directories defined in sys.path, similar as for module search path
'''