# OBJECT ORIENTED PROGRAMMING

# Python is a versatile programming language that supports various programming styles, 
# including object-oriented programming (OOP) through the use of objects and classes

# An object is any entity that has attributes and behaviors
# For example, a parrot is an object. It has:
 # attributes - name, age, color, etc.
 # behavior - dancing, singing, etc.

# Similarly, a class is a blueprint for that object

# Class and Object
class Parrot:
    # class attributes
    name = ''
    age = 0

# parrot1 object -- instance of Parrot Class
parrot1 = Parrot() # parrot1 & parrot2 are reference(value) to respective objects
parrot1.name = 'Blu'
parrot1.age = 10

# another object: parrot2
parrot2 = Parrot()
parrot2.name = 'Woo'
parrot2.age = 15

# access attributes
print(f'{parrot1.name} is {parrot1.age} years old')
print(f'{parrot2.name} is {parrot2.age} years old')

















# Key Points to Remember
'''
* Object-Oriented Programming makes the program easy to understand as well as efficient

* Since the class is sharable, the code can be reused

* Data is safe and secure with data abstraction

* Polymorphism allows the same interface for different objects, so programmers can write efficient code
'''