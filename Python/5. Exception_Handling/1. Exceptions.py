# Exceptions

# An exception is an unexpected event that occurs during program execution
''' 
division_by_zero = 4 / 0
print(division_by_zero)

The above code causes an exception as it is not possible to divide a number by 0


Here, while trying to divide 4 / 0, the program throws a system exception ZeroDivisionError

Traceback (most recent call last):
 File "<string>", line 1, in <module>
ZeroDivisionError: division by zero
'''

# Python Logical Errors (Exceptions)
# Errors that occur at runtime (after passing the syntax test) are called exceptions or logical errors
'''
For instance, they occur when we

    - try to open a file(for reading) that does not exist (FileNotFoundError)
    - try to divide a number by zero (ZeroDivisionError)
    - try to import a module that does not exist (ImportError) and so on

Whenever these types of runtime errors occur, Python creates an exception object
If not handled properly, it prints a traceback to that error along with some details about why that error occurred
'''

# Built-in Exceptions
# Illegal operations can raise exceptions. 
# There are plenty of built-in exceptions in Python that are raised when corresponding errors occur

# We can view all the built-in exceptions using the built-in local() function as follows:
print(dir(locals()['__builtins__']))
# Here, locals()['__builtins__'] will return a module of built-in exceptions, functions, and attributes and dir allows us to list these attributes as strings

# Some of the common built-in exceptions in Python programming along with the error that cause them:

'''
Exception                   Cause of Error
-------------------------------------------
AssertionError              Raised when an assert statement fails
AttributeError              Raised when attribute assignment or reference fails
FloatingPointError          Raised when a floating point operation fails
ImportError                 Raised when the imported module is not found
IndexError                  Raised when the index of a sequence is out of range
KeyError                    Raised when a key is not found in a dictionary
NameError                   Raised when a variable is not found in local or global scope
RuntimeError                Raised when an error does not fall under any other category
SyntaxError                 Raised by parser when syntax error is encountered
IndentationError            Raised when there is incorrect indentation
ZeroDivisionError           Raised when the second operand of division or modulo operation is zero
'''

# we can also define our own exceptions in Python (Custom Exceptions)

# Error and Exception
# Errors represent conditions such as compilation error, syntax error, error in the logical part of the code, 
# library incompatibility, infinite recursion, etc
# Errors are usually beyond the control of the programmer and we should not try to handle errors.

# Exceptions can be caught and handled by the program