# Main Function

# how can a Python file tell whether you're running it directly or another file is borrowing its code?
# Python has no required "starting function"
# Some languages (C, Java) always begin at a function called main. Python just reads your file from top to bottom, like following a recipe line by line.

'''
A file can be used in two ways

    As a script: you run it yourself with python helloworld.py.
    As a module: another file does import helloworld to use what's inside it.

Importing a file also runs its top-level code
'''

'''
__name__ is a name tag Python gives each file

Python sets this variable automatically, and its value depends on how the file is being used:

How the file is used	        Value of __name__
------------------------------------------------------------------
Run directly	                "__main__"
Imported	                    the file's name, e.g. "helloworld"

Think of "__main__" as a badge saying "you're the one in charge."
'''


# Using if conditional with __name__
# Refer module_example.py file to understand better