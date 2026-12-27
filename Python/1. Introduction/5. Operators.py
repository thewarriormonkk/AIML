# OPERATORS
# Operators are special symbols in Python that carry out arithmetic or logical computation
# The value that the operator operates on is called the operand
print(2+3)

'''
+ is operator
2 and 3 are operands
5 is o/p of the operation

'''

# Types: Arithmetic, Comparison (Relational), 
# Logical (Boolean), Bitwise, Assignment, Special

# Arithmetic Operators
sum = 5 + 6
sub = 7 - 2
mul = 5 * 2
division = 10 / 2
modulus = 13 % 10 # remainder
floor_division = 22 // 3 # division that results into whole (quotient) adjusted to the left in number line
exponent = 5 ** 2
print(sum, sub, mul, division, modulus, floor_division, exponent)


# Comparison Operators
# Used to compare values, either returns True or False

greater = 5 > 2
lesser = 3 < 6
equalTo = 7 == 8
notEqual = 7 != 9
greaterOrEqual = 7 >= 5
lessOrEqual = 5 <= 3
print(greater, lesser, equalTo, notEqual, greaterOrEqual, lessOrEqual)

# Logical Operators
# and, or, not

x = True
y = False
print(x and y)
print(x or y)
print(not x, not y)


# Bitwise Operators
# Bitwise operators act on operands as if they were string of binary digits
# It operates bit by bit, hence the name

x = 10 # 0000 1010 in binary
y = 4 #  0000 0100

bitAND = x & y # 0000 0000
bitOR = x | y #  0000 1110
bitNOT = ~x # 1111 0101
bitXOR = x ^ y # 0000 1110
rightShift = x >> 2 # 0000 0010 # 2
leftShift = x << 2 # 0010 1000 # 

print(bitAND, bitOR, bitNOT, bitXOR, rightShift, leftShift)

# Assignment Operators
# used to assign values to variables
x = 5
x += 5 # Equivalent to: x = x + 5 (same applicable for all other operators as well)
x >>= 5 # x = x >> 5
x |= 5  # x = x | 5


# Special Operators
# Python have some special operators like identity or membership operator

# Identity Operators
# is and is not are the identity operators in Python
# They are used to check if two values (or variables) are located on the same part of the memory. Two variables that are equal does not imply that they are identical


'''
is: True if the operands are identical (refer to same object)
is not: True if the operands are not identical (do not refer to the same object)
'''

x1 = 5
y1 = 5
x2 = 'Hello'
y2 = 'Hello'
x3 = [2, 3, 4]
y3 = [2, 3, 4]
print(x1 is not y1, x2 is y2, x3 is y3)

'''
x1 and y1 are integers of same values, so they are equal as well as identical. 
Same is the case with x2 and y2 (strings). 
But x3 and y3 are list. They are equal but not identical. 
Since list are mutable (can be changed), interpreter locates them separately in memory although they are equal
'''

# Membership Operators
'''
in and not in are the membership operators in Python
They are used to test whether a value or variable is found in a sequence (string, list, tuple, set and dictionary)
In a dictionary we can only test for presence of key, not the value.
'''

x = 'Hello World'
y = {1: 'a', 2: 'b'}
print('H' in x)
print('hello' not in x)
print(1 in y)
print('a' in y)

'''
'H' is in x but 'hello' is not present in x (Python is case sensitive)
Similary, 1 is key and 'a' is the value in dictionary y
Hence, 'a' in y returns False
'''