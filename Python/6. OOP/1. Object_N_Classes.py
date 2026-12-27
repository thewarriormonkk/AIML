# CLASSES AND OBJECTS

# An object is simply a collection of data (variables) and methods (functions)
# Similarly, a class is a blueprint for that object


# Classes
'''
A class is considered a blueprint of objects

We can think of the class as a sketch (prototype) of a house 
It contains all the details about the floors, doors, windows, etc

Based on these descriptions, we build the house; the house is the object

Since many houses can be made from the same description, we can create many objects from a class


An object is called an instance of a class
Suppose Bike is a class then we can create objects like bike1, bike2, etc from the class
'''

# Example 1
# define a class
class Bike:
    name = ''
    gear = 0

# create object of class
bike1 = Bike()

# access attributes and assign new values
bike1.gear = 11
bike1.name = 'Mountain Bike'

print(f'Name: {bike1.name}, Gears: {bike1.gear}')

# Above, we have accessed and modified the properties of an object using the . notation

# Above, Bike is: class name, name/gear: attributes inside class
#NOTE: Variables inside a class are called attributes


# Create Multiple Objects of a Python Class
class Employee:
    # define a property
    employee_id = 0

employee1 = Employee()
employee2 = Employee()

employee1.employee_id = 101
employee2.employee_id = 102

print(f'Employee ID: {employee1.employee_id}')
print(f'Employee ID: {employee2.employee_id}')


# Methods
# We can also define a function inside a Python class
# A Python function defined inside a class is called a method

class Room:
    length = 0.0
    breadth = 0.0

    # method to calculate area
    def calculate_area(self):
        print('Area of Room:', self.length * self.breadth)

study_room = Room()

study_room.length = 42.5
study_room.breadth = 30.8

study_room.calculate_area()


# Constructors
# Earlier we assigned a default value to a class attribute
# However, we can also initialize values using the constructors, For Example:
class Bike:

    # constructor function
    def __init__(self, name=''):
        self.name = name

bike1 = Bike("Yamaha")
print(bike1.name)

'''
Here, __init__() is the constructor function that is called whenever a new object of that class is instantiated

The constructor above initializes the value of the name attribute.

We have used the self.name to refer to the name attribute of the bike1 object

If we use a constructor to initialize values inside a class, we need to pass the corresponding value during the object creation of the class
'''

# In Python, a constructor is a special method associated with a class that is used when creating an object. It helps initialize an object's attributes (data)
# self refers to the current object (instance) on which a method is being called
# self is not a reserved keyword in Python. It is simply a naming convention, can also use this/something-else instead of self
# However, always use self because it is the universally accepted Python convention

# Is __init__() actually a constructor?
'''
Technically, __init__() is an initializer, not the actual constructor
Python has two different methods involved:
Method	        Purpose
------------------------
__new__()	    Creates and returns a new object
__init__()	    Initializes the newly created object with attributes


student1 = Student("Rahul", 22)
             |
             v
       __new__()
             |
             v
     Object is created
             |
             v
       __init__()
             |
             v
    Attributes initialized
             |
             v
       student1 ready
'''