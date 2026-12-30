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


# 4 Pillars of OOPS: Encapsulation, Abstraction, Inheritance, Polymorphism

# 1. Encapsulation: "Who can touch my data?"
# Keep data together with the methods that control it, so it isn't changed carelessly. An ATM lets you withdraw money, but you can't reach in and edit your balance.
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance      # "private"

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Invalid amount")

    def get_balance(self):
        return self.__balance

# All normal changes go through withdraw(), which enforces the rules. Python's privacy is not strict: __balance is only renamed internally (to _BankAccount__balance).


# 2. Abstraction: "What do I need to know to use this?"
# Show what something does and hide how. You press the brake without knowing the hydraulics
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass                          # what, not how

class UPI(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} by UPI")

class Card(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} by card")

# Payment() itself can't be created. It's a contract saying every payment type must provide pay()


# 3. Inheritance: "What can I reuse?"
# A child class gets the parent's attributes and methods. Use it for "is a" relationships
class SavingsAccount(BankAccount):    # a savings account IS A bank account
    def add_interest(self):
        print(f"Interest: ₹{self.get_balance() * 0.04}")

s = SavingsAccount(1000)
s.withdraw(200)        # inherited
s.add_interest()       # its own: Interest: ₹32.0


# 4. Polymorphism: "Can the same call behave differently?"
def checkout(method):
    method.pay(500)

checkout(UPI())     # Paid ₹500 by UPI
checkout(Card())    # Paid ₹500 by card

'''
Pillar	                Main goal	                    Clue in code
---------------------------------------------------------------------
Encapsulation	        Protect data	                __balance, methods guarding it
Abstraction	            Hide complexity	                ABC, @abstractmethod
Inheritance	            Reuse code	                    class Child(Parent)
Polymorphism	        One interface, many behaviors	method.pay() works on different objects



Encapsulation vs abstraction: encapsulation stops outside code from meddling with the insides
Abstraction means outside code doesn't need to understand the insides

Abstraction vs polymorphism: abstraction defines the promise ("there will be a pay()")
Polymorphism is the different objects fulfilling it in their own ways

Inheritance vs polymorphism: inheritance is about getting code from a parent
Polymorphism is about behavior varying, and in Python it can happen without any inheritance


One example often uses several pillars at once: UPI inherits from Payment, which provides abstraction, and checkout uses polymorphism
'''


# Key Points to Remember
'''
* Object-Oriented Programming makes the program easy to understand as well as efficient

* Since the class is sharable, the code can be reused

* Data is safe and secure with data abstraction

* Polymorphism allows the same interface for different objects, so programmers can write efficient code
'''