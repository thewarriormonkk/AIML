# STRINGS

# A string is a sequence of characters enclosed inside quotes (either double or single quotes)
# It is used to store and work with textual data in any language or symbol set supported by Unicode

# 'Opus' is a string and btw 'O', 'p', 'u', 's' these single characters are also strings themselves

# Multiline Strings
messsage = """ To avoid pain, they avoid pleasure.
To avoid death, they avoid life. """
print(messsage)
messsage = ''' First Line
Sencond Line
'''
print(messsage)

# Access String Characters
# A string is a sequence, like a list or a tuple
# This means characters in a string are ordered, and each one is associated with an integer, known as index
model = 'ChatGPT'
print(model[0], model[4])

# Similar to other sequences in Python, strings also support negative indexing
print(model[-1])
print(model[-2])

# If we try to access a character outside index range, we get an IndexError
# print(model[8]) # IndexError

# We can access a portion of a string (or any sequence) using colon : operator, known as slicing
print(model[0:4])

# Strings are Immutable: we can't modify them
model = 'ChatGPT' 
# model[0] = 'W' # will give: TypeError: 'str' object does not support item assignment

print(model) 

# However, what we can do is create a modified version of the original string and assign it to a variable, without modifying the original string itself
model = 'Opus'
version = '5'
model = model + ' ' + version
print(model) 

# In above program, we are concatenating strings 'Opus', ' ' and '5' using + operator to create a new string
# Note that we are not modifying strings 'Opus', ' ' and '5'; that's not possible

# String Methods: replace() & len()
text = 'ChatGPT is great.'
new_text = text.replace('ChatGPT', 'Claude')
print(new_text)
# replace() method returns a new string with 'ChatGPT' replaced by 'Claude'

print(len(text)) # returns length (num of characters)

# membership test
print('Chat' in 'ChatGPT')
print('Claude' not in 'ChatGPT')

# Iterate through a String
model = 'Opus'
for c in model:
    print(c)

# Escape Sequences
# Escape sequences are used to include certain characters, such as quotes and newlines, inside a string
# Suppose a string has both single and double quotation marks as its characters. In such case, we can't do something like this:

'''
example = "He said, "What's there?""

print(example) # Error

Here, Python interpreter treats "He said, " as a string and doesn't know how to interpret the rest of the text. Hence, above code results in an error
To solve this issue, we use escape character \ in Python.
'''

example = "He said, \"What's there?\""
example = 'He said, "What\'s there?"'
print(example)

'''
Escape Sequence                     Description
------------------------------------------------
\\                                  Backslash
\'                                  Single quote
\"                                  Double quote
\b                                  ASCII Backspace
\n                                  ASCII Linefeed
\r                                  ASCII Carriage Return
\t                                  ASCII Horizontal Tab
'''

# String Formatting (f-Strings)
# Python f-strings are used to create a new string by combining values and variables
company = 'Google'
field = 'AI'
message = f'{company} is an {field} company.'
print(message)