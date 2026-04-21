#syntax to create a vriable variablename = value assocated
#while defining any vairables make sure u r giving a meaninful name to it
empID = 101 #a=101
empSalary = 45000.5 #b=45000.50
empName = "Surendra  Jaganadam" #c="surendra jagandam"
#string is atype which we will define information in double quote

#perform sum operation on 2 varoables of integer data type
num1 = 10
num2 = 30

sum = num1 + num2
print(sum)# want to print something like this sum of 2 number is 30
print("sum of 2 numbers is: ", sum)

#addition of 2 float variables
fnum1 = 10.50
fnum2 = 20.50

fsum = fnum1 + fnum2
print("sum of 2 float numbers is: ", fsum)

#lets try to add 2 strings
str1 = "heloo "
str2 = "world"

print(str1 + str2)

print(type(empID))
print(type(empSalary))
print(type(empName))
#github copilot --> AI Pair programmer --> developers & testers --> to write our test ina faster manner

print(isinstance(empID, int))
print(isinstance(empSalary, float))
print(isinstance(empName, str))
