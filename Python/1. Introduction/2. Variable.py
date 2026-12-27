# Variables and Literals

# VARIABLES
# Variable: a container (storage area) to hold data
num = 10 # we use the assignment operator = to assign a value to a variable
site_name = 'programiz.pro'

''' 
Type inference (sometimes called type reconstruction) is the automatic detection of the type of an expression

Python is a type-inferred language, we don't have to explicitly define the variable type. 
It automatically knows that programiz.pro is a string and declares the site_name variable as a string 
'''

print(site_name)

# Changing the Value of a Variable
site_name = 'apple.com'
print(site_name)

# Assigning Multiple Values to Multiple Variables
a, b, c = 5, 3.2, 'Hello'
print(a, b, c)

# Same Value to multiple Variables
site1 = site2 = 'google.com'
print(site1, site2)


# Rules for Naming Python Variables
# Starting character: Must begin with a letter (a–z, A–Z) or an underscore (_). 
                    # It cannot start with a number (e.g., 2var is invalid, var2 is valid)
# Allowed characters: Can only contain letters, numbers (0–9), and underscores (_). 
                    # Spaces and special characters like -, @, $, or % are not allowed
# Case sensitivity: Names are case-sensitive, meaning age, Age, and AGE are treated as three separate variables

# No reserved keywords as variable names (such as if, else, for, while, class, True, or return) 

#NOTE
# Create a name that makes sense. For example, vowel makes more sense than v
# If you want to create a variable name having two words, use underscore to separate them



# LITERALS
# Are Representations of fixed values in a program. They can be numbers, characters, or strings, etc. For example, 'Hello, World!', 12, 23.0, 'C', etc.
# Literals are often used to assign values to variables or constants. For example
site_name = 'programiz.com'
# Above: site_name is a variable & 'programiz' is a literal

# Types of Literasl

# Numeric Literals: immutable (unchangeable)
# 1. Integer Literals: without decimal parts, i.e. 5, -11, 0, 12, etc.
# 2. Floating-Point Literals: contain decimal parts, i.e. 2.5, 6.76, 0.0, -9.45, etc.
# 3. Complex Literals: represent complex numbers, i.e. a + bj, 6 + 9j, etc.
# Above a is real and b is imaginary part

# String Literals: texts wrapped inside quotation marks
"This is a string."
'This is also a string.'


# Boolean Literals: True and False
is_pass = True
is_pass = False

# Character Literals: Character literals are unicode characters enclosed in a quote
some_character = 'S'
print(type(some_character))

# Special Literal: Python contains one special literal None. We use it to specify a null variable
value = None
print(type(value))

# Collection Literals
# list literal
fruits = ["apple", "orange", "mango"]

# tuple literal
numbers = (1, 2, 3, 4, 5)

# dictionary literal
alphabets = {'a': 'apple', 'b': 'ball'}

# set literal
vowels = {'a', 'e', 'i', 'o', 'u'}




# Everything in Python is an Object  

# In general, Python follows the PEMDAS rule when deciding the order of operations
print(((1 + 3) * (9 - 2) / 2) ** 2)


# Variables defined inside the function body cannot be accessed outside of the function
# We refer to a variable's scope as the part of the code where it is accessible. Variables defined inside a function (like pay_aftertax) have a local scope of that function only. However, variables defined outside all functions (like pay_parttime) have a global scope and can be accessed anywhere

# Booleans
# Booleans are used to represent the truth value of an expression. Since 1 < 2 is a true statement, z_three takes on a value of True
z_three = (1 < 2)
print(z_three)
print(type(z_three))


# When you multiply an integer or float by a boolean with value True, it just returns that same integer or float (and is equivalent to multiplying by 1). 
# If you multiply an integer or float by a boolean with value False, it always returns 0. This is true for both positive and negative numbers. 
# If you multiply a string by a boolean with value True, it just returns that same string. 
# And if you multiply a string by a boolean with value False, it returns an empty string (or a string with length zero).

# When you add booleans, adding False is equivalent to adding 0, and adding True is equivalent to adding 1.

# Strings
# If we have a string that is convertible to a float, we can use float().

# This won't always work! For instance, we can convert "10.43430" and "3" to floats, but we cannot convert "Hello, Python!" to a float.
print(True + False)
print(True + True)