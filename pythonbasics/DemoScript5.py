# '' or "" or """ """ ''' '''
string1 = 'heloo'
string2 = "world"
string3 = """
this is a
multi line string"""

#to get characters from the string we use indexing concept
"""
0th index ==> 1st character
1st index ==> 2nd character
2nd index ==> 3rd character


99thindex ==> 100th character

String are immutable i.e we cannot change the characters of the string once it is created

comparsion : == 

upper :


"""
print(string1[0]) #h should be returned
# string1[0]= 'H'
string1 = "Heloo"
print(string1)

print(string1 == string2) #true or false
print(string1 != string2) #true or false

string3 = "heloo, "
string4 = "world"

print(string3+string4)

#how many characers r there in the string --> len()
print(len(string1))

