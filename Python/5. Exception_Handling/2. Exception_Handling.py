# Exception Handling

# Since exceptions abnormally terminate the execution of a program, it is important to handle exceptions
# In Python, we use the try...except block to handle exceptions

# try...except Block
try:
    # code that may cause exception
    pass
except:
    # code to run when exception occurs
    pass

# When an exception occurs, it is caught by the except block. 
# The except block cannot be used without the try block

# Example
try:
    numerator = 10
    denominator = 0
    result = numerator / denominator
    print(result)
except:
    print("Error: Denominator can't be 0")

# If none of the statements in the try block generates an exception, the except block is skipped

# Catching Specific Exceptions
# For each try block, there can be zero or more except blocks. Multiple except blocks allow us to handle each exception differently
# The argument type of each except block indicates the type of exception that can be handled by it
try:
    even_numbers = [2, 4, 6, 8]
    print(even_numbers[5])
except ZeroDivisionError:
    print("Denominator can't be 0.")
except IndexError:
    print("Index Out of Bound.")

'''
Here, we are trying to access a value to the index 5. Hence, IndexError exception occurs.

When the IndexError exception occurs in the try block,

    * The ZeroDivisionError exception is skipped
    * The set of code inside the IndexError exception is executed
'''

# try with else clause
# In some situations, we might want to run a certain block of code if the code block inside try runs without any errors
# For these cases, you can use the optional else keyword with the try statement
# program to pri"nt the reciprocal of even numbers
try:
    num = int(input("Enter a number: "))
    assert num % 2 == 0
except:
    print("Not an even number!")
else:
    reciprocal = 1/num
    print(reciprocal)

# Above, the assert statement in the code checks that num is an even number; 
# if num is odd, it raises an AssertionError, triggering the except block

# Above, if we pass 0, we get ZeroDivisionError as the code block inside else is not handled by preceding except

# NOTE: Exceptions in the else clause are not handled by the preceding except clauses


# assert keyword
'''
assert condition

Think of assert as a way of telling Python:

"I expect this condition to be TRUE. If it isn't, raise an error/exception"

For Example:
'''

num = 10
assert num % 2 == 0
print("Number is even")

'''
- num % 2 calculates the remainder when 10 is divided by 2.
- The remainder is 0.
- Therefore, num % 2 == 0 evaluates to True.
- Since the condition is True, Python continues executing the program
'''

# Now consider
# num = 7
# assert num % 2 == 0
# print('Number is even')

'''
Above code's output: AssertionError

- 7 % 2 gives 1
- 1 == 0 evaluates to False
- The assertion fails
- Python raises an AssertionError
- The print() statement is never executed
'''

#NOTE: When an assertion fails, Python raises an exception called AssertionError


# try...finally
# finally block is always executed no matter whether there is an exception or not
# finally block is optional. And, for each try block, there can be only one finally block

try:
    numerator = 10
    denominator = 0

    result = numerator / denominator
    print(result)
except:
    print('Error: Denominator can\'t be 0.')
finally:
    print('This is finally block.')