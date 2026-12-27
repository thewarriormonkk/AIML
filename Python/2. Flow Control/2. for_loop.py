# for LOOP
# for statement is used to loop through any iterable object, 
# including sequences such as lists, strings and dictionaries

# Syntax
'''
for item in sequence:
    # Run this block of code

Read above code as: for each item in sequence, run this block of code
'''

# Iterating through a list
models = ['Fable', 'ChatGPT', 'Gemini']

for model in models:
    print(model)
    print('----')


# Indentation in Loop
# Indentation (spaces at the beginning of a statement) is part of the Python syntax
# We use indentation to specify a block of code, such as the body of a loop

numbers = [1, 2, 3]

for num in numbers:
    print(f'Processing: {num}')
    print(f'Done with: {num}')

print('All done.')
# print('All done') is outside the loop. Therefore, this statement is executed only once at the end


# For Loop with range() function & iterating through a string
# range() fn returns a sequence of numbers
for i in range(1, 11):
    print(i)

language = 'Python'
for char in language:
    print(char)

# Break and Continue Statements
# break statement: terminates loop immediately when it's encountered
for num in range(1, 11):
    if num == 3:
        break
    print(num)

# continue Statement: skips the current iteration of the loop and continues with the next iteration
for num in range(1, 6):
    if num == 3:
        continue
    print(num)

# for Loop with else
# for loop can have optional else clause: unique to python
# code inside the else clause is executed when the loop is finished
# However, if the loop is terminated by using a break statement, the else block will not be executed
# also valid for while loop

stock = ['Laptop', 'Keyboard', 'Mouse']
order = input('Enter the product you want to buy: ')

for product in stock:
    if product == order:
        print(f'{order} is available. Adding to cart.')
        break
else:
    print(f'Sorry, {order} is out of stock.')

# using for Loop without using items
for _ in range(0, 4):
    print('Hello')

# Example: Sum of Natural Numbers
nth_num = int(input("Enter the nth natural number: "))

total_sum = 0

for num in range(1, nth_num+1):
    total_sum = total_sum + num
print(sum)


# Nested for Loops
# A loop can also contain another loop inside it, known as a nested loop. 
# In a nested loop, the inner loop is executed once for each iteration of the outer loop

attributes = ['Electric', 'Fast']
cars = ['Tesla', 'Porsche', 'Mercedes']

for attribute in attributes:
    for car in cars:
        print(attribute, car)

    print('----')