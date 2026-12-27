# INHERITANCE

# Being an object-oriented language, Python supports class inheritance
# It allows us to create a new class from an existing one

# The newly created class is known as the subclass (child or derived class)
# The existing class from which the child class inherits is known as the superclass (parent or base class)

# Example: Inheritance
class Animal:

    # attribute and method of the parent class
    name = ''

    def eat(self):
        print('I can eat.')

# inherit from Animal
class Dog(Animal):

    # new method in subclass
    def display(self):

        # access name attribute of superclass using self
        print('My name is', self.name)

# object of subclass
labrador = Dog()

# accessing superclass attribute and method
labrador.name = 'Rohu'
labrador.eat()

# calling subclass method
labrador.display()

# In the above example, we have derived a subclass Dog from a superclass Animal
# https://www.programiz.com/sites/default/files/python-inheritance-example.png


# IS-A Relationship
# Inheritance is an is-a relationship
# That is, we use inheritance only if there exists an is-a relationship between two classes, For Example
    # Car is a Vehicle
    # Apple is a Fruit
    # Cat is an Animal

# Here, Car can inherit from Vehicle, Apple can inherit from Fruit, and so on


# Method Overriding
# what if the same method is present in both the superclass and subclass?
# In this case, the method in the subclass overrides the method in the superclass -> method overriding
class Animal:
    name = ''

    def eat(self):
        print('I can eat.')

class Dog(Animal):

    def eat(self):
        print('I like to eat bones.')

labrador = Dog()
labrador.eat()

# Above, eat() method of the Dog subclass overrides the same method of the Animal superclass

# super() Function
# if we need to access the superclass method from the subclass, we use the super() function
class Animal:
    name = ''

    def eat(self):
        print('-- I can eat --')

class Dog(Animal):

    def eat(self):

        # call eat() method of superclass
        super().eat()
        print('-- I like to eat bones --')

labrador = Dog()
labrador.eat()

# Above, when we call the eat() method using the labrador object
# Both the overridden and the superclass version of the eat() method is executed


# Types of Inheritance
'''
There are 5 different types of inheritance in Python:

# Single Inheritance: a child class inherits from only one parent class
# Multiple Inheritance: a child class inherits from multiple parent classes
# Multilevel Inheritance: a child class inherits from its parent class, which is inheriting from its parent class
# Hierarchical Inheritance: more than one child class are created from a single parent class
# Hybrid Inheritance: combines more than one form of inheritance
'''

# Uses of Inheritance
'''
Code Reusability: Since a child class can inherit all the functionalities of the parent's class, this allows code reusability

Efficient Development: Once a functionality is developed, we can simply inherit it which allows for cleaner code and easy maintenance

Customization: Since we can also add our own functionalities in the child class, we can inherit only the useful functionalities and define other required features
'''