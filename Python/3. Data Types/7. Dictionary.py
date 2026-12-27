# DICTIONARY

# Dictionary is a collection of items, similar to lists and tuples
# However, unlike lists and tuples, each item in a dictionary is a key-value pair (consisting of a key and a value)
country_capitals = {
    'Germany': 'Berlin',
    'Canada': 'Ottawa',
    'England': 'London'
}
print(country_capitals)

# Dictionary keys must be immutable, such as tuples, strings, integers, etc. We cannot use mutable (changeable) objects such as lists as keys.
# The keys of a dictionary must be unique. If there are duplicate keys, the later value of the key overwrites the previous value
# We can also create a dictionary using a Python built-in function dict()

# keys of a dictionary must be immutable
# valid dictionary: integer as a key
my_dict = {1: 'one', 2: 'two', 3: 'three'}

# valid dictionary: tuple as a key
my_dict = {(1, 2): 'one two', 3: 'three'}

# invalid dictionary: Error: using a list as a key is not allowed
# my_dict = {1: 'Hello', [1, 2]: 'Hello Hi'}

# valid dictionary: string as a key, list as a value
my_dict = {'USA': ['Chicago', 'California', 'New York']}

# Dictonary values cab be any data type, including mutable types
# The dictionary itself is mutable. You can freely add new key-value pairs, delete existing ones, or reassign a key to point to a completely new value after the dictionary is created

# Keys of Dictionary must be unique
# If there are duplicate keys, the later value of the key overwrites the previous value
hogwarts_houses = {
    'Harry Potter': 'Gryffindor',
    'Hermione Granger': 'Gryffindor',
    'Ron Weasley': 'Gryffindor',
    # duplicate key with different house
    'Harry Potter': 'Slytherin'
}
print(hogwarts_houses)


# Access Dictionary Items
country_capitals = {
    'Germany': 'Berlin',
    'Canada': 'Ottawa',
    'England': 'London'
}
print(country_capitals['Germany'], country_capitals['England'])

# using get() method: returns value of specified key in dictionary
result = country_capitals.get('Canada')
print(result)

# Add Items to a Dictionary
country_capitals = {
    'Germany': 'Berlin',
    'Canada': 'Ottawa'
}
print(country_capitals)

country_capitals['Italy'] = 'Rome'
print(country_capitals)

# Remove Items
del country_capitals['Germany']
print(country_capitals)

# using pop() method to remove an item: it removes and returns an element from a dictionary having the given key
marks = {'Physics': 67, 'Chemistry': 72, 'Math': 89}
element = marks.pop('Physics')
print(element, marks)

# to remove all items
country_capitals = {
    'Germany': 'Berlin',
    'Canada': 'Ottawa'
}
country_capitals.clear()
print(country_capitals, len(country_capitals))

# Change Dictionary Items
# dictionaries are mutable (changeable)
# can change the value of a dictionary element by referring to its key
country_capitals = {
    'Germany': 'Berlin',
    'Italy': 'Naples',
    'England': 'London'
}
country_capitals['Italy'] = 'Rome'
print(country_capitals)
country_capitals.update({'India': 'Delhi'})
print(country_capitals)

# Iterate Through a Dictionary
# A dictionary is an ordered collection of items (starting from Python 3.7), therefore it maintains the order of its items

# iterate through dictionary keys
for country in country_capitals:
    print(country)

# iterate through dictionary values
for capital in country_capitals:
    print(country_capitals[capital])


# An ordered collection in Python is a data structure that preserves the exact sequence in which elements are added. 
# When you iterate over it or print it, the items always appear in that predictable insertion order
# Example: list, tuple, string, dictionary {set is an unordered collection}

# length of a dictionary
print(len(country_capitals))

# membership test
# in operator checks whether a key exists; it doesn't check whether a value exists or not
print('Germany' in country_capitals)
print('India' not in country_capitals)


# Dictionary Methods
'''
Function                            Description
------------------------------------------------
pop()                               removes the item with the specified key
update()                            adds or changes dictionary items
clear()                             remove all the items from the dictionary
keys()                              returns all the dictionary's keys
values()                            returns all the dictionary's values
get()                               returns the value of the specified key
popitem()                           returns the last inserted key and value as a tuple
copy()                              returns a copy of the dictionary
'''

print(country_capitals.popitem(), country_capitals.keys(), country_capitals.values())


# dict() Constructor: creates a dictionary in Python
# Different forms of dict() constructors are:
'''
class dict(**kwarg)
class dict(mapping, **kwarg)
class dict(iterable, **kwarg)

NOTE: **kwarg: let us take arbitrary number of keyword arguments


A keyword argument is an argument preceded by an identifier (eg. name=)
Hence, the keyword argument of the form kwarg=value is passed to dict() constructor to create dictionaries
dict() doesn't return any value (returns None)
'''

# Example 1: Create Dictionary Using keyword arguments only
numbers = dict(x=5, y=0)
print(numbers, type(numbers))
empty = dict()
print(empty, type(empty))

# Example 2: Create Dictionary Using Iterable
# keyword argument in not passed
numbers1 = dict([('x', 5), ('y', -5)])
#keyword argument is also passed
numbers2 = dict([('x', 5), ('y', -5)], z=8)
print(numbers1, numbers2)

# zip() creates an iterable in Python 3
numbers3 = dict(zip(['x', 'y', 'z'], [1, 2, 5]))
print(numbers3)

# Create Dictionary using Mapping
numbers1 = dict({'x': 4, 'y': 5}) # we don't need to use dict() in this code
print(numbers1)
numbers2 = {'x': 4, 'y': 5}
print(numbers2)
numbers3 = dict({'x': 4, 'y': 5}, z=8)
print(numbers3)



