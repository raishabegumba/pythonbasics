#Dictionary has key value pair {}, insertion order & we can add edit change or delete the value from this
employee = {
    "empName": "Surendra Jaganadam",
    "empID": 101,
    "empSalary": 45000.50,
    "empRole": "Developer"
}
student = {"studentName": "John", "studentID": 201, "studentGrade": "A"}
print(student)

carData = {
    "carBrand": "Toyota",
    "carModel": "Camry",
    "carYear": 2020,
    "carPrice": 24000.75,
    "carColor": ["Red", "Blue", "Black"]
}


student["age"]= 20 #adding new key value pair
# student.pop("studentID")
# student.popitem()
# print(student.get("studentID"))
# print(student)
# print(student)
# print(student.items())
print(student.keys())
print(student.values())
if "age" in student:
    print("Age is present in student dictionary")
else:
    print("Age is not present in student dictionary")

"""
if "value" in dict:
dict() --> using this w can create dictionary
pop(key) --> removes the key value pair based on key
popitem() --> removes the last inserted key value pair
clear() --> removes all key value pairs
copy() --> creates a shallow copy of the dictionary
get(key) --> returns the value for the specified key
items() --> returns a view object of the dictionary's key-value pairs
keys() --> returns a view object of the dictionary's keys
values() --> returns a view object of the dictionary's values
APItesting --> { and also it has some multiple values for a variable or key}
 

"""

# staff = dict(staffName="Alice", staffID=301, staffDepartment="HR")