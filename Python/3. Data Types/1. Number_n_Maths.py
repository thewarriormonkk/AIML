# NUMBERS, TYPE CONVERSION AND MATHEMATICS

# number data types are used to store numeric values
# Python supports integers, floating-point numbers and complex numbers
# They are defined as int, float, and complex classes in Python

'''
int - holds signed integers of non-limited length
float - holds floating decimal points, accurate up to 15 decimal places
complex - holds complex numbers
'''

# Number Systems
'''
- numbers we deal with every day are of the decimal (base 10) number system
- but computer programmers need to work with binary (base 2), hexadecimal (base 16) and octal (base 8) number systems

--------------------------------
Number System           Prefix
--------------------------------
Binary                  0b or 0B
Octal                   0o or 0O
Hexadecimal             0x or 0X
'''

print(0b1101011)
print(0xFB + 0b10)
print(0o15)


# Type Conversion
# Operations like addition, subtraction convert integers to float implicitly (automatically), if one of the operands is float
print(1 + 2.0) # prints 3.0

# Explicit
print(int(2.3))
print(int(-2.8))
print((float(5)))
print(type(complex('3+5j')))


# Random Module: can generate random numbers
# Python offers the random module to generate random numbers or to pick a random item from an iterator
# These are pseudo-random number as the sequence of number generated depends on the seed
# If the seeding value is same, the sequence will be the same. For example, if we use 2 as the seeding value, we will always see the following sequence
import random
random.seed(2)

# The output will always follow the sequence
# Since this generator is completely deterministic, it must not be used for encryption purpose
print(random.random())
print(random.random())
print(random.random())


'''
Function                            Description
------------------------------------------------
seed(a=None, version=2)             Initialize the random number generator
randrange(start, stop[, step])      Returns a random integer from the range
randint(a, b)                       Returns a random integer between a and b inclusive
choice(seq)                         Return a random element from the non-empty sequence
shuffle(seq)                        Shuffle the sequence (i.e. list, string, tuple, etc.)
random()                            Return the next random floating point number in the range [0.0, 1.0)
uniform(a, b)                       Return a random floating point number between a and b inclusive
'''

print(random.randrange(10, 20))

list1 = ['a', 'b', 'c', 'd', 'e']

# get random item from list1
print(random.choice(list1))

# shuffle list1
random.shuffle(list1)

# print shuffled list1
print(list1)

# print random element
print(random.random())


# Mathematics
# Python offers the math module to carry out different mathematics like trigonometry, logarithms, probability and statistics
# math module is a standard module in Python and is always available. To use mathematical functions under this module, you have to import the module using import math

# this module does not support complex datatypes ( cmath module is the complex counterpart)
# It gives access to the underlying C library functions
import math
math.sqrt(4)

print(math.pi)
print(math.cos(math.pi))
print(math.exp(10))
print(math.log10(1000))
print(math.sinh(1))
print(math.factorial(6))
print(math.ceil(2.3))
print(math.floor(2.7))
print(math.pow(2, 3))
print(math.e)
