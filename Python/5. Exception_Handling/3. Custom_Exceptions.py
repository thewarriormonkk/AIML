# CUSTOM EXCEPTIONS

# sometimes we may need to create our own custom exceptions that serve our purpose

# Defining Custom Exceptions
# we can define custom exceptions by creating a new class that is derived from the built-in Exception class
# Syntax
'''
class CustomError(Exception):
    ...
    pass
try:
    ...
except CustomError:
    ...


Here, CustomError is a user-defined error which inherits from the Exception class
'''

#NOTE: When we are developing a large Python program, it is a good practice to place all the user-defined exceptions that our program raises in a separate file
#NOTE: Many standard modules define their exceptions separately as exceptions.py or errors.py (generally but not always)

# Example: User-Defined Exception

#define Python user-defined exceptions
class InvalidAgeException(Exception):
    'Raised when the input value is less than 18'
    pass

# we need to guess the number
number = 18

try:
    input_num = int(input('Enter a number: '))
    if input_num < number:
        raise InvalidAgeException
    else:
        print('Eligible to Vote')

except InvalidAgeException:
    print('Execution occurred: Invalid Age')



'''
In the above example, we have defined the custom exception InvalidAgeException 
by creating a new class that is derived from the built-in Exception class

when input_num is smaller than 18, this code generates an exception

When an exception occurs, the rest of the code inside the try block is skipped

The except block catches the user-defined InvalidAgeException exception and statements inside the except block are executed
'''

# Customizing Exception Classes
# We can further customize this class to accept other arguments as per our needs
class SalaryNotInRangeError(Exception):
    ''' Exception raised for errors in the input salary.

    Attributes:
        salary -- input salary which caused the error
        message -- explanation of the error
    '''

    def __init__(self, salary, message='Salary is not in (5000, 15000) range'):
        self.salary = salary
        self.message = message
        super().__init__(self.message)

salary = int(input('Enter salary amount: '))
if not 5000 < salary < 15000: # equivalent to: 5000 < salary and salary < 15000
    raise SalaryNotInRangeError(salary)