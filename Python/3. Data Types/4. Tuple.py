# TUPLES

# A tuple is an ordered sequence of elements grouped together as a single unit
# Tuple is similar to a list in Python
# The difference between the two is that we cannot change the elements of a tuple once it is assigned

# Creating a Tuple
my_tuple = () # empty tuple
my_tuple = (1, 2, 3)
my_tuple = (1, 'Hello', '3.4')
my_tuple = ('mouse', [8, 4, 6], (1, 2, 3))

# In Python, commas create tuples, not parentheses. Parentheses are mainly used for clarity or grouping

# tuple can be created without parentheses
# parentheses are optional but is a good practice to write it
my_tuple = 3, 4.6, 'dog' # also called tuple packing
a, b, c = my_tuple # tuple unpacking
print(a, b, c)

# Creating a tuple with one element is a bit tricky
# Having one element within parentheses is not enough
# We will need a trailing comma to indicate that it is in fact a tuple
my_tuple = ('hello')
print(type(my_tuple))

my_tuple = ('hello',)
print(type(my_tuple))

my_tuple = 'hello', # parentheses is optional
print(type(my_tuple))

# Accessing Elements in a Tuple
my_tuple = ('p', 'y', 't', 'h', 'o', 'n')
print(my_tuple[0], my_tuple[5])

# print(my_tuple[6])  # will give error: IndexError: list out of range
# nested index
n_tuple = 'mouse', [8, 4, 6], (1, 2, 3)
print(n_tuple[0][3])
print(n_tuple[1][1])

# negative indexing
print(n_tuple[-1], n_tuple[-2])

# Slicing
my_tuple = ('p', 'r', 'o', 'g', 'r', 'a', 'm', 'm', 'i', 'n', 'g')
print(my_tuple[1:4]) # elements 2nd to 4th
print(my_tuple[:-7]) # beginning to 4th
print(my_tuple[7:]) # 7th to end
print(my_tuple[:]) # beginning to end

# Changing or Deleting a Tuple
'''
Unlike lists, tuples are immutable
This means that elements of a tuple cannot be changed once it has been assigned
But if the element is itself a mutable datatype like list, its nested items can be changed
We can also assign a tuple to different values (reassignment)
'''

my_tuple = (4, 2, 3, [6, 5])
print(my_tuple)
# my_tuple[1] = 9 # we can't change an element in a tuple
# above will give -> TypeError: 'tuple' object does not support item assignment

my_tuple[3][0] = 9 # but item of mutable element can be changed
print(my_tuple)

my_tuple = (1, 2, 3) # tuples can be reassigned
print(my_tuple)

# We can use + operator to combine two tuples, it is also called concatenation
# The * operator repeats a tuple for the given number of times
# These operations result into a new tuple
new_tuple1 = (1, 2, 3) + (4, 5, 6)
new_tuple2 = ('Repeat',) * 4
print(new_tuple1, new_tuple2)

# we cannot delete or remove items from a tuple
# but deleting the tuple entirely is possible using the keyword del
my_tuple = ('p', 'r', 'o', 'g', 'r', 'a', 'm')
# del my_tuple[3] # can't delete item, will give rror -> TypeError: 'tuple' object doesn't support item deletion
del my_tuple # can delete entire tuple
# print(my_tuple) # NameError: name 'my_tuple' is not defined

# Tuple Methods
my_tuple = ('a', 'p', 'p', 'l', 'e')
print(my_tuple.count('p'))
print(my_tuple.index('l'))

'''
Built-in Functions with Tuple
Function                                Description
---------------------------------------------------------
all()                                   Return True if all elements of the tuple are true (or if the tuple is empty)
any()                                   Return True if any element of the tuple is true. If the tuple is empty, return False
enumerate()                             Return an enumerate object. It contains the index and value of all the items of tuple as pairs
len()                                   Return the length (the number of items) in the tuple
max()                                   Return the largest item in the tuple
min()                                   Return the smallest item in the tuple
sorted()                                Take elements in the tuple and return a new sorted list (does not sort the tuple itself)
sum()                                   Retrun the sum of all elements in the tuple
tuple()                                 Convert an iterable (list, string, set, dictionary) to a tuple
'''

# membership test
my_tuple = ('a', 'p', 'p', 'l', 'e')
print('a' in my_tuple)
print('b' in my_tuple)
print('g' not in my_tuple)

# Iterating Through a Tuple
for element in my_tuple:
    print(element)


'''
Tuples and list look quite similar except the fact that one is immutable and the other is mutable
We generally use tuple for heterogeneous (different) datatypes and list for homogeneous (similar) datatypes

Advantages of Tuple over List
* Since tuple are immutable, iterating through tuple is faster than with list. 
  So there is a slight performance boost.
* Tuples that contain immutable elements can be used as key for a dictionary.
  With list, this is not possible.
* If we have data that doesn't change, implementing it as tuple will guarantee that it remains write-protected

'''


# In Python, the comma is the tuple constructor—parentheses only group expressions or prevent syntax ambiguity
'''

Why Commas Make the Tuple

• Grammar design: Python's grammar treats comma-separated expressions as tuples by default (x = 1, 2 creates a tuple).
• Parentheses do double duty: () already groups expressions (like (2 + 3) * 4) and wraps function call arguments. If () made a tuple on its own, (5) could not be a plain grouped integer.
• Single-element rule: Writing (5,) includes the comma that creates the tuple; writing (5) only groups 5

* Empty tuples: () is the only way to write an empty tuple literal since , alone is invalid
'''

# In Python, a tuple is both an iterable and a sequence
# every sequence is an iterable, but not every iterable is a sequence
# An iterable is any object you can loop over one item at a time, 
# whereas a sequence is a specific, ordered type of iterable that supports integer indexing and has a known length

# Why it is an Iterable?
# An iterable is any object you can loop over one element at a time (using a for loop, list comprehension, or functions like sum() and list())
# Because a tuple implements the __iter__() method, you can step through its items sequentially

# Why it is a Sequence?
# A sequence is an ordered collection of items that supports integer indexing and has a defined length
# According to the official Python Documentation, tuple is classified as an immutable sequence type (alongside str and range) because it supports:
 # Indexing
 # Slicing
 # Length checking
 # Membership testing