# DIRECTORY AND FILES MANAGEMENT

# A directory is a collection of files and subdirectories
# A directory inside a directory is known as a subdirectory
# Python has the os module that provides us with many useful methods to work with directories and files

# Get Current Directory: getcwd()
# This method returns the current working directory in the form of a string
import os

print(os.getcwd())


# Changing Directory: chdir()
# The new path that we want to change into must be supplied as a string to this method
# And we can use both the forward-slash / or the backward-slash \ to separate the path elements
import os
os.chdir('../6. OOP')

print(os.getcwd())
os.chdir('../7. Files')


# List Directories and Files: listdir()
# All files and sub-directories inside a directory can be retrieved using the listdir() method
# This method takes in a path and returns a list of subdirectories and files in that path
# If no path is specified, it returns the list of subdirectories and files from the current working directory
print(os.getcwd())

# list all sub-directories
print(os.listdir())
print(type(os.listdir()))
print(os.listdir('../7. Files'))


# Making a New Directory: mkdir()
# This method takes in the path of the new directory. If the full path is not specified, the new directory is created in the current working directory
# os.mkdir('test2')
print(os.listdir())


# Renaming a Directory or a File: rename()
'''
rename() takes in two arguments:
1. old name
2. new name
'''
# os.rename('test', 'new_test')
print(os.listdir())


# Removing Directory or File: remove() or rmdir()
print(os.getcwd())
# os.remove('testfile.py')


# use rmdir() to delete an empty directory
# os.mkdir('empty_dir')
# os.rmdir('empty_dir')

# In order to remove a non-empty directory, we can use the rmtree() method inside the shutil module
# os.mkdir('new_dir')
os.chdir('new_dir')
# os.mkdir('new_dir2')
print(os.getcwd())
os.chdir('..')

import shutil
shutil.rmtree('new_dir')


# NOTE: These functions permanently delete the files or directories



# Get the Full Path of the Current Working Directory
# Example 1: Using pathlib module
import pathlib

# path of the given file
print(pathlib.Path('my_file.txt').parent.absolute())

# current working directory
print(pathlib.Path().absolute())

'''
Using the pathlib module, you can get the current working directory.

* Pass the file's name in Path() method
* parent gives the logical parent of the path and absolute() gives the absolute path of the file
* pathlib.Path().absolute() gives the current working directory
'''


# Example 2: Using os module
import os

# path of the given file
print(os.path.dirname(os.path.abspath('my_file.txt')))

# current working directory
print(os.path.abspath(os.getcwd())) # abspath() method to get an absolute path