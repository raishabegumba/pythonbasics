#operators: special symbols that performs operations on variables
"""
Arthemitic Operators: + , -  *, /, %
a = 20
b = 10
#addtio example
print("sum is : ", a+b)
#subtraction example:
print("subtraction is: ", a-b)
#multiple:
print("multiple example:  ", a*b)
#division:
print("division is : ", a/b)
#modulus:
print("modulus is : ", a%b)

Assignment operator: = , += , -= , *= , /= , %=
+= :
a = a + 10 , can be written as a += 10
a = a- 10, can be wrriten as a -= 10

a = 10
a += 10 # a = a + 10
print(" a+= example : ", a)
a -= 5 # a = a - 5
print(" a-= example : ", a)
a *= 2 # a = a * 2
print(" a*= example : ", a)
a /= 5 # a = a / 5
print(" a/= example : ", a)
a %= 3 # a = a % 3
print(" a%= example : ", a)

Comparison Operators: == , != , > , < , >= , <=
4 == 4 : true
4 != 4 : false
4 > 2 : true
4 < 2 : false

4 >= 2 : true
4 <= 2 : false
print("example for == operator: ", 5 == 5)
print("example for != operator: ", 5 != 5)
print("example for > operator: ", 5 > 2)
print("example for < operator: ", 5 < 2)
print("example for >= operator: ", 5 >= 5)
print("example for <= operator: ", 5 <= 2)

Logical operator: and , or , not
A B  A && B  A || B
T T    T      T
T F    F      T
F T    F      T
F F    F      F

a = 10
b = 20
c = 5

print( a>b and a>c)
print(a>b or a>c)
# print(a>b)
print(not a>b)

python special operators
identity operator: is , is not ==> ++> to check whether 2 values are located at same memory location or not
x1 = 5
y1 = 5
x2= "hello"
y2= "hello"
print(x1 is y1) #true
print(x2 is y2) #true
print(x1 is not y1) #false
print(x2 is not y2) #false
membership operator: in , not in ==> ++> to check whether a value is present in a sequence or not

"""
name = "surendra"
print("s" in name) #true
print("x" in name) #false
print("s" not in name) #false
print("x" not in name) #true





