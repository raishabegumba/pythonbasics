#Dictionary has key value pair {}
employee = {
    "empName": "Surendra Jaganadam",
    "empID": 101,
    "empSalary": 45000.50,
    "empRole": "Developer"
}

print(employee)

#immutable key & values are mutable
print(employee["empName"])

del employee["empID"]
print(employee)