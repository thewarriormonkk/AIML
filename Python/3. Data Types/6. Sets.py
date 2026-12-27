# SETS

# A set is a collection of unique data, meaning that elements within a set cannot be duplicated
# Sets are unordered hash tables

# A set can have any number of items and they may be of different types (integer, float, tuple, string, etc.)
# But a set cannot have mutable elements like lists, sets or dictionaries as its elements

student_id = {112, 114, 116, 118, 115}
print(student_id)

vowel_letters = {'a', 'e', 'i', 'o', 'u'}
print(vowel_letters)

mixed_set = {'Hello', 110, -2, 'Bye'}
print(mixed_set)

# NOTE: When we run this code, we might get output in a different order
        # This is because the set has no particular order


# Creating an Empty Set in Python
# Empty curly braces {} will make an empty dictionary in Python
# To make a set without any elements, we use set() function without any argument
empty_set = set()
empty_dictionary = {}
print(type(empty_set), type(empty_dictionary))

# Duplicate Items in a Set
numbers = {2, 4, 6, 6, 2, 8}
print(numbers) # set can't contain duplicate items

# Add and Update Set Items
# Sets are mutable, however, since they are unordered, indexing has no meaning

# Add Item: add()
numbers = {21, 34, 54, 12}
print(numbers)
numbers.add(33)
print(numbers)

# Update Set
#  update() method is used to update the set with items of other collection types (lists, tuples, sets, etc). For example
companies = {'Lacoste', 'Ralph Lauren'}
tech_companies = ['apple', 'google', 'apple']
companies.update(tech_companies)
print(companies)

# a collection refers to a container data type used to store, organize, and manage multiple items within a single variable
# Built-in Collection Data Types: List, Tuple, Set, Dictionary

# Remove: discard()
removedValue = companies.discard('apple')
print(companies)

# Built-in Functions
'''
Function                                            Description
----------------------------------------------------------------
all()                                               returns True if all elements of the set are true (or if the set is empty)
any()                                               returns True if any element of the set is true. If the set is empty, returns False
enumerate()                                         returns an enumerate object. It contains the index and value for all the items of the set as a pair
len()                                               returns the length (the number of items) in the set
max()                                               returns the largest item in the set
min()                                               returns the smallest item in the set
sorted()                                            returns a new sorted list from elements in the set(does not sort the set itself)
sum()                                               returns the sum of all elements in the set
'''

# Iterate Over a Set
fruits = {'Apple', 'Peach', 'Mango'}
for fruit in fruits:
    print(fruit)

# Find Number of Set Elements
even_numbers = {2, 4, 6, 8}
print(len(even_numbers))


# SET OPERATIONS
# mathematical set operations: union, intersection, subtraction, and symmetric difference

# Union of Two Sets (A & B): includes all elements of A and B
# use: | or union()
A = {1, 3, 5}
B = {0, 2, 4}
print(A | B)
print(A.union(B)) # A | B and union() is equivalent to A U B set operation

# Set Intersection: include all common elements
A = {1, 3, 5}
B = {1, 2, 3}
print(A & B)
print(A.intersection(B)) # both equivaluent to A ^ B

# Difference between Two Sets: include elements of set A that are not in set B
print(A - B)
print(A.difference(B))

# Symmetric Difference (set A & B): includes all elements of A and B without common elements
A = {2, 3, 5}
B = {1, 2, 6}
print(A ^ B)
print(A.symmetric_difference(B))

# Check if two sets are equal
A = {1, 3, 5}
B = {3, 5, 1}
if A == B:
    print('Set A & B are equal.')
else:
    print('Set A & B are not equal.')


# set() method: creates a set in python, takes single iterable(optional) as parameter
list_numbers = [1, 2, 3, 4, 5]
numbers_set = set(list_numbers)
print(type(numbers_set), type(list_numbers), numbers_set)


# Other Set Methods
'''
Method                                  Description
----------------------------------------------------
add()                                   adds an element to the set
clear()                                 removes all elements from set
copy()                                  returns a copy of the set
difference()                            returns the difference of two or more sets as a new set
difference_update()                     removes all elements of another set from this set
discard()                               removes an element from the set if it is a member. (Do nothing if the element is not in set)
interesection()                         returns the intersection of two sets as a new set
intersection_update()                   updates the set with the intersection of itself and another
isdisjoint()                            returns True if two sets have a null intersection
issubset()                              returns True if another set contains this set
issuperset()                            returns True if this set contains another set
pop()                                   removes and returns an arbitrary set element. Raises KeyError if the set is empty
remove()                                removes an element from the set. If the element is not a member, raises a KeyError
symmetric_difference()                  returns the symmetric difference of two sets as a new set
symmetric_difference_update()           updates a set with the symmetric difference of itself and another
union()                                 returns the union of sets in a new set
update()                                updates the set with the union of itself and others
'''
