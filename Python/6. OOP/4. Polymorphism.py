# POLYMORPHISM

# What is Polymorphism?
# The literal meaning of polymorphism is the condition of occurrence in different forms
# Polymorphism is a very important concept in programming
# It refers to the use of a single type entity (method, operator or object) to represent different types in different scenarios

# Example 1: Polymorphism in addition operator
# For integer data types, + operator is used to perform arithmetic addition operation
print(1 + 2)

# Similarly, for string data types, + operator is used to perform concatenation
print('Python' + ' ' + 'Programming')

'''
Above, a single operator + has been used to carry out different operations for distinct data types
This is one of the most simple occurrences of polymorphism in Python
'''

# Function Polymorphism
# There are some functions in Python which are compatible to run with multiple data types, ex: len()
print(len('Programiz'))
print(len(['Python', 'Java', 'C']))
print(len({'Name': 'John', 'Address': 'Nepal'}))

# Here, we can see that many data types such as string, list, tuple, set, and dictionary can work with the len() function
# However, we can see that it returns specific information about specific data types


# Class Polymorphism
# We can use the concept of polymorphism while creating class methods as Python allows different classes to have methods with the same name
class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f'Cat. Name is {self.name}. Age is {self.age}.')

    def make_sound(self):
        print('Meow')

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f'Dog. Name is {self.name}. Age is {self.age}.')

    def make_sound(self):
        print('Bark')

cat1 = Cat('Kitty', 2.5)
dog1 = Dog('Puppy', 4)

for animal in (cat1, dog1):
    animal.make_sound()
    animal.info()
    animal.make_sound()

'''
Above, we have not created a common superclass or linked the classes together in any way
Even then, we can pack these two different objects into a tuple and iterate through it using a common animal variable
It is possible due to polymorphism
'''


# Polymorphism and Inheritance
# We can redefine certain methods and attributes specifically to fit the child class, which is known as Method Overriding
# Polymorphism allows us to access these overridden methods and attributes that have the same name as the parent class
from math import pi

class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        pass

    def fact(self):
        return 'I am 2D shape.'

    def __str__(self):
        return self.name

class Square(Shape):
    def __init__(self, length):
        super().__init__('Square')
        self.length = length

    def area(self):
        return self.length ** 2

    def fact(self):
        return 'Squares have each angle equal to 90 degrees.'

class Circle(Shape):
    def __init__(self, radius):
        super().__init__('Circle')
        self.radius = radius

    def area(self):
        return pi*self.radius**2

a = Square(5)
b = Circle(3)
print(b)
print(a)
print(b.fact())
print(a.fact())
print(b.area())

'''
Above, we can see that the methods such as __str__(), which have not been overridden in the child classes, are used from the parent class

Due to polymorphism, the Python interpreter automatically recognizes that the fact() method for object a(Square class) is overridden. So, it uses the one defined in the child class

On the other hand, since the fact() method for object b isn't overridden, it is used from the Parent Shape class

https://www.programiz.com/sites/default/files/python-polymorphism.png
'''

# NOTE: Method Overloading, a way to create multiple methods with the same name but different arguments, is not possible in Python

# The idea behind polymorphism is this: you write code once, and each object handles the details in its own way
# Suppose you want the total area of several shapes. Without polymorphism, your code has to know every type:
def total_area(shapes):
    total = 0
    for s in shapes:
        if s["type"] == "square":
            total += s["side"] ** 2
        elif s["type"] == "circle":
            total += 3.14 * s["radius"] ** 2
        # every new shape means editing this function
    return total


# With polymorphism, each shape knows how to calculate its own area:
class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

def total_area(shapes):
    return sum(s.area() for s in shapes)

print(total_area([Square(4), Circle(1)]))  # 19.14