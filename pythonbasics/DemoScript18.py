"""
constructor :: also looks like a method itself , ideally for our methods we have differnt nameas as per our widh
where as constructor name is fixed with the name __init__()


"""

class StudentData:
    def __init__(self,name, age):
        self.name = name
        self.age = age

    def print_data(self):
        print("Student Age:", self.age)
        print("Student Name:", self.name)

stu = StudentData("surendra", 25)
stu.print_data()

# class Employee:
#     name = "surendra"
#     def __init__(self, name):
#         print(name)
#         print(self.name)
#
# emp = Employee("jagandam")


# class studentDetails:
#     def __init__(self):
#         print("this is a constructor")
#     def studentInfo(self):
#         print("student info")
#
# stu = studentDetails()
