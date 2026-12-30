# OPERATOR OVERLOADING

# Operator overloading in Python lets us define how built-in operators (like +, -, *, or ==) behave when applied to objects of our custom classes
# We achieve this by implementing special "magic" or dunder (double underscore) methods inside our class

'''
The + operator can perform addition on two numbers, merge two lists, or concatenate two strings

With some tweaks, we can use the + operator to work with user-defined objects as well
This feature in Python, which allows the same operator to have different meanings depending on the context is called operator overloading
'''

# Special Functions
'''
In Python, methods that have two underscores, __, before and after their names have a special meaning
For example, __add__(), __len__() etc.

These special methods can be used to implement certain features or behaviors
'''

# using __add__() method to add two numbers
number1 = 5
number2 = number1.__add__(6)
print(number2)

'''
It is possible to use the __add__() method on integers because:
    * Everything in Python is an object, including integers
    * Integers have the __add__() method defined that we can use

    
In fact, the + operator internally calls the __add__() method to add integers and floats



Special Functions in Python
----------------------------
Function
	Description

__init__()
	Initialize the attributes of the object

__str__()
	Returns a string representation of the object

__len__()
	Returns the length of the object

__add__()
	Adds two objects

__call__()
	Call objects of the class like a normal function
'''


# How to Use Operator Overloading?
# Suppose we want to use the + operator to add two user-defined objects
# Since the + operator internally calls the __add__() method, if we implement this method in a class, we can make objects of that class work with the + operator

# Example: Add Two Coordinates (Without Overloading)
class Point:
    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y

    def add_points(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Point(x, y)

p1 = Point(1, 2)
p2 = Point(2, 3)
p3 = p1.add_points(p2)

print((p3.x, p3.y))


# Example: Add Two Coordinates (With Overloading)
class Point:
    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y

    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Point(x, y)

p1 = Point(1, 2)
p2 = Point(2, 3)

# calls __add__() method
p3 = p1 + p2

print((p3.x, p3.y))


# Don't Misuse Operators
# In the above program, we could have easily used the + operator for subtraction like this:
def __add__(self, other):
    x = self.x - other.x
    y = self.y - other.y
    return Point(x, y)

# Now the + operator in the above code performs subtraction of points
# Even though the program works without errors, you should absolutley avoid this
# We should always use oeprators appropriately during operator overloading

# Similarly, we can overload other operators as well
'''
Operator                Expression                 Internally
-----------------------------------------------------------------

Addition                p1 + p2                     p1.__add__(p2)

Subtraction             p1 - p2                     p1.__sub__(p2)

Multiplication          p1 * p2                     p1.__mul__(p2)

Power                   p1 ** p2                    p1.__pow__(p2)

Division                p1 / p2                     p1.__truediv__(p2)

Floor Division          p1 // p2                    p1.__floordiv__(p2)

Remainder (modulo)      p1 % p2                     p1.__mod__(p2)

Bitwise Left Shift      p1 << p2                    p1.__lshift__(p2)

Bitwise Right Shift     p1 >> p2                    p1.__rshift__(p2)

Bitwise AND             p1 & p2                     p1.__and__(p2)

Bitwise OR              p1 | p2                     p1.__or__(p2)

Bitwise XOR             p1 ^ p2                     p1.__xor__(p2)

Bitwise NOT             ~p1                         p1.__invert__()
'''


# Overloading Comparison Operators
# Python does not limit operator overloading to arithmetic operators
# We can overload comparison operators as well

# Example: overload the < operator to compare two objects of the Person class based on their age
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # overload < operator
    def __lt__(self, other):
        return self.age < other.age

p1 = Person('Ram', 24)
p2 = Person('Krishna', 28)

print(p1 < p2)
print(p1 > p2)


# special functions that we need to implement to overload other comparison operators
'''
Operator                    Expression              Internally
---------------------------------------------------------------
Less than                   p1 < p2                 p1.__lt__(p2)

Less than or equal to       p1 <= p2                p1.__le__(p2)

Equal to                    p1 == p2                p1.__eq__(p2)

Not equal to                p1 != p2                p1.__ne__(p2)

Greater than                p1 > p2                 p1.__gt__(p2)

Greater than or equal to    p1 >= p2                p1.__ge__(p2)
'''

# Advantages of Operator Overloading
'''
Improves code readability by allowing the use of familiar operators
Ensures that objects of a class behave consistently with built-in types and other user-defined types
Makes it simpler to write code, especially for complex data types
Allows for code reuse by implementing one operator method and using it for other operators
'''