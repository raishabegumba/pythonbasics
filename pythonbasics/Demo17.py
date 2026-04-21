"""
static method -->   a method which belongs to the class and not to the object of the class
i can create a static method by using a decorator called @staticmethod
we can access static method using class name or using object of the class
instance method --> a method which belongs to the object of the class

example:
Students --> class --> name  age, examPattern


"""

class student:
    @staticmethod
    def examPattern(self):
        print("this is an static method")

    def attendance(self):
        print("this is an instance method")

stu = student()
stu.attendance()
# stu.examPattern(10)

student.examPattern(10)