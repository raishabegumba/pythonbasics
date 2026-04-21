
empName = "surendra" # global variable

# def print_info():
#     designation= "developer" # local variable
#     print("Employee Name:", empName)

def print_data():
    global empName
    empName = "radha"
    #this is a local variable its not updating the global variable value

print_data()
print(empName)


# print_info()
# print("Employee Designation:", designation) : you cant access this outside the function

"""
scope of a variable:
1. local variable --> variable defined within a function
2. global variable (global keyword) --> variable defined outside a function

"""