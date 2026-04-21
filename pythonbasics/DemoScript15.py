# def sum(a,b):
#     return a + b
#
# print(sum(5,10))
# print(sum(b=20,a=15))

def larger_number(a,b):
    if a > b:
        return a,b
    else:
        return b,a

result = larger_number(2,3)
print(type(result))

# def add_numbers(*nums):
#     total =0
#     for n in nums:
#         total = total + n # total += n
#     return total
#
# print(add_numbers(5,10))
# print(add_numbers(5,10,15))
# print(add_numbers(5,10,15,20))



"""
i want to create only 1 method which allows  me toadd 2 or 3 or 4 or 5 numbers together
this concept we call it as an arbitrary arguments
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total


function -->  
method --> if a function is defined within a class then its going to a be called method

"""