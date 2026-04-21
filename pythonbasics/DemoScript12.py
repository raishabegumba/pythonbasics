#Tuple is similar to our list, we cannot modify this once it is created ()
# yes of course , insertion order immutable
empID = (101, 102, 103, 104, 101)
names = ("John", "Doe", "Alice", "Bob", "John")
print(empID)

# empID[0] = 901 editing it w
# print(len(empID))

"""
can we delete any element in the tuple?
we can retrive data based on its index and even - index also
-1 --> last element
-2 --> second last element
check whetehr some text is there or not using 'in' operator
count(): 
list: we can change
tuple: we cannot change
if i ask u to chnage element in tuple how u will ?
we will change from tuple to list and then change the value and later convert it back to tuple
list(ttuplename)
tuple(ltistname)


duplicate_names = list(names)

slice to get group of values from tuple
"""
list_names = list(names) #this line converts tuple into a list
list_names.insert(2, "Daya")
list_names.insert(3, "saya")
list_names.insert(4, "Maya")

names = tuple(list_names) #this line converts list back to tuple
print(names)

print(names[2:4])
print(names[-4:-2])

# print(names.count("John"))
# if "John" in names:
#     print("John is present in names tuple")
# else:
#     print("John is not present in names tuple")

# print(empID[0])
# print(empID[-2])

# del empID[0]