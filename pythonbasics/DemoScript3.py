#Python type conversion: it is the process of converting one data type to another data type
#Implicit type conversion: it is done by python interpreter automatically
#Explicit type conversion: it is done by the user manually
# when we start writing down the code , ur copilit is giving suggestions if u want to accept the suggestion press tab and if u dont want then esape

#example on implicit conversion:
int_num = 100
float_num = 25.67
sum = int_num + float_num
print("sum of int & float is : ", sum)

#example on explicit conversion:
# there are few builtin functions like int(), flaot(), str() etc to perfom explicit conversion
num_int = 100
num_string = "123"
# sum = num_int + num_string
# print("sum of int & string is : ", sum)
# convert the streing into integer
num_converted = int(num_string)
sum = num_int + num_converted
print("sum of int & string is : ", sum)