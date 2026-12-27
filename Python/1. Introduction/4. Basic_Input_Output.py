# BASIC INPUT OUTPUT

# Python Output
print('Python is powerful')
# Actual syntax of the print function: 5 parameters
# print(object= separator= end= file= flush=)

# Object: value(s) to be printed
# sep (optional) - allows us to separate multiple objects inside print().
# end (optional) - allows us to add add specific values like new line "\n", tab "\t"
# file (optional) - where the values are printed. It's default value is sys.stdout (screen)
# flush (optional) - boolean specifying if the output is flushed or buffered. Default: False

# Example 1
print('Good Morning!')
print('It is rainy today.')
# Above, value for 'end' is not used, hence it takes the default value '\n'
# So we get o/p in 2 different lines

# Example 2
print('Good Morning!', end=' ') # o/p in single line separated by space
print('It is rainy today.')

# Example 3
print('New Year', 2027, 'See you soon!', sep='. ')

name = 'Ram'
print(name)
print('Python is ' + 'awesome.')

# Output Formatting: used sometimes to make o/p look attractive
# using: str.format() method
x = 5
y = 10
print('The value of x is {} and y is {}'.format(x, y))

# f-strings (modern standard)
x = 1
y = 2
print(f'Value of x is {x} and y is {y}') 

# Python Input: To take input from user we use: input() function
num = input('Enter a number: ')
print('You entered:', num)
print(type(num)) # IMPORTANT: type(num) returns <class 'str'>

# To convert input into a number: int() or float()
num = int(input("Enter a new number: "))
print(num, type(num))


