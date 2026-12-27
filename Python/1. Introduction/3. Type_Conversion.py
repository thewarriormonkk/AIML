# TYPE CONVERSION

# type conversion is the process of converting data of one type to another. For example: converting int data to str

# Types
# Implicit Conversion - automatic type conversion
# Explicit Conversion - manual type conversion


# Implicit Type Conversion
# Python automatically converts one data type to another

# int to float: example where Python promotes the conversion of the lower data type (integer) to the higher data type (float) to avoid data loss
integer_num = 123
float_num = 1.23

new_num = integer_num + float_num
print(new_num, type(new_num))

# NOTE: We get TypeError, if we try to add str and int. 
#   For example, '12' + 23. Python is not able to use Implicit Conversion in such conditions, 
# in such cases we have to use explicit conversion



# Explicit Type Conversion
# in this case users convert the data type of an object to required data type
# We use the built-in functions like int(), float(), str(), etc to perform explicit type conversion
# This type of conversion is also called typecasting because the user casts (changes) the data type of the objects


# Addition of str and int using explicit conversion
num_string = '12'
num_int = 23

num_string = int(num_string)

num_sum = num_string + num_int
print(num_sum, type(num_sum))


# Points to Remember
'''
1. Type Conversion is the conversion of an object from one data type to another data type.
2. Implicit Type Conversion is automatically performed by the Python interpreter.
3. Python avoids the loss of data in Implicit Type Conversion.
4. Explicit Type Conversion is also called Type Casting, the data types of objects are converted using predefined functions by the user.
5. In Type Casting, loss of data may occur as we enforce the object to a specific data type.
'''
