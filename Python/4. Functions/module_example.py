# Python Module

def add(a, b):
    result = a + b
    return result

# Here, we have defined a function add() inside a module named module_example


# Suppose we change the content of the module_example.py file to the following:
def main():
    print('Hello World')

if __name__ == '__main__':
    main()

# if we run above as a script via command line then o/p will be:
# Hello World

# However, when we run it as a module by importing it in the main.py file, no output is displayed since the main() function is not called

# Here (in module_example.py file), we have created a custom main() function in the helloworld.py file. It is executed only when the program is run as a standalone script and not as an imported module.

# This is the standard way to explicitly define the main() function in Python. 
# It is one of the most popular use cases of __name__ variable of a Python file.