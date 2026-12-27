# MULTIPLE INHERITANCE

# A class can be derived from more than one superclass in Python. This is called multiple inheritance
# For example, a class Bat is derived from superclasses Mammal and WingedAnimal
class Mammal:
    def mammal_info(self):
        print('Mammals can give direct birth.')

class WingedAnimal:
    def winged_animal_info(self):
        print('Winged animals can flap.')

class Bat(Mammal, WingedAnimal):
    pass

b1 = Bat()
b1.mammal_info()
b1.winged_animal_info()


# Multilevel Inheritance
# In Python, not only can we derive a class from the superclass but we can also derive a class from the derived class
# This form of inheritance is known as multilevel inheritance
class SuperClass:
    def super_method(self):
        print('Super Class method called')

class DerivedClass1(SuperClass):
    def derived1_method(self):
        print('Derived class 1 method called')

class DerivedClass2(DerivedClass1):
    def derived2_method(self):
        print('Derived class 2 method called')

d2 = DerivedClass2()

d2.super_method()
d2.derived1_method()
d2.derived2_method()

# Method Resolution Order (MRO)
# If two superclasses have the same method (function) name and the derived class calls that method
# then Python uses the MRO to search for the right method to call
class SuperClass1:
    def info(self):
        print('SuperClass 1')

class SuperClass2:
    def info(self):
        print('SuperClass 2')

class Derived(SuperClass1, SuperClass2):
    pass

d1 = Derived()
d1.info()

'''
Above, when info() is called using the d1 object of the Derived class, Python uses the MRO to determine which method to call

In this case, the MRO specifies that methods should be inherited from the leftmost superclass first, so info() of SuperClass1 is called rather than that of SuperClass2
'''