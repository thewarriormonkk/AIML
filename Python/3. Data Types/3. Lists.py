# LIST

# Python has several data types that let us group items together 
# Lists are one of the most frequently used and versatile data types
# lists are mutable and we can add and update items of a list

# Creating a List
cart = ['T-shirt', 'Lamp', 'Pen']
print(cart)

# list of mixed data types
my_list = [1, 'Python', 3.14, False]

# emtpy list
my_list = []

# list() function converts an iterable (such as strings, range() etc.) into a list
vowels = 'aeiou'
vowels_list = list(vowels)
print(vowels_list)

# Accessing List Items
languages = ['Python', 'Swift', 'C++']
print(languages[0], languages[2])

# Negative Indexing
# index of the last item is -1, the index of the second last item is -2 and so on
print(languages[-1], languages[-3])

# we can also extract or update a portion of a list (or any other sequence) easily using the slicing operator :

# Adding and Updating Items
cart = ['T-Shirt', 'Pen', 'Pencil']
print(cart)
cart[0] = 'Notebook'
print(cart)

# adding items: use append() method to add an item at the end of a list
cart.append('Eraser')
print(cart)

# if we need to add all the items from another list (or any other iterable), we can use the extend() method
cart = ['T-shirt', 'Lamp', 'Pen']
fav_items = ['Headphones', 'Book']
cart.extend(fav_items)
print(cart)

# use insert() method: to insert an item at a specified position
cart = ['T-Shirt', 'Lamp', 'Pen']
cart.insert(2, 'Book')
print(cart)

# Remove Items from a List
'''
remove(): removes the specified item from a list
pop(): removes and returns the last item (if an index is not provided)
       this helps us implement lists as stacks (last in, first out data structure)
clear(): empties a list

- we can also delete individual items or even the whole list itself using the del keyword
'''

cart = ['T-shirt', 'Lamp', 'Pen', 'Book', 'Notebook', 'Eraser']
cart.remove('Pen')
print(cart)

last_item = cart.pop()
print(cart)
print(last_item)

random_item = cart.pop(2)
print(cart, random_item)

cart.clear()
print(cart)

cart = ['T-shirt', 'Lamp', 'Pen', 'Book']
del cart[3]
print(cart)
del cart
# print(cart) # if run will give error: NameError: name 'cart' is not defined


# Copying a List
# Suppose we have a favorite_items list and we want to copy it to the cart list
# If we use the = operator to copy a list, it may feel like it's working but there is an underlying issue
favorite_items = ['T-Shirt', 'Lamp', 'Pen']
cart = favorite_items

# add an item to favorite_items list
favorite_items.append('Book')
print(f'favorite_items = {favorite_items}')
print(f'cart = {cart}')

# Above, we've added "Book" to the favorite_items. However, this also updates the cart list automatically. This happens because = doesn't make a copy. 
# Instead, assignment makes the cart variable point to the same favorite_items list in memory
# To solve this issue, we use copy() method
favorite_items = ['T-shirt', 'Lamp', 'Pen']
cart = favorite_items.copy()  # or cart = favorite_items[:]
favorite_items.append('Book')
print(f'favorite_items = {favorite_items}')
print(f'cart = {cart}')

# copy() method returns a shallow copy of a list, this means means the copied list is different from the initial list

'''
Other Python List Methods
------------------------------------
Method                  Description
------------------------------------
index()                 returns the index of the first matched item
count()                 returns the count of the specified item
sort()                  sorts the list in ascending/descending order (does changes in same list), Returns None (modifies the list in-place)
reverse()               reverses the list
copy()                  returns the shallow copy of a list
len()                   returns the number of items in a list
enumerate()             
max()
min()
sorted()                returns sorted list of items (new list)
'''

favorite_items = ['Mango', 'Banana', 'Milk']
size = len(favorite_items)
print(size)

# List Membership Test
result = 'Mango' in favorite_items
print(result)
result = 'Grapes' in favorite_items
print(result)

# Iterating Through a List
cart_items = ['T-shirt', 'Lamp', 'Pen']
for item in cart_items:
    print(item)



