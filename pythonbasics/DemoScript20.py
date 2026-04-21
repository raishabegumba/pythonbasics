"""
overiding:
contact with a name as surendra
in the same mobile if i try to save another contact with the same name it should give an alert that contact already exists
when 2 class are in relataion n if we want to overvide the logic present in the parent class in the child class
then this concepts is called as overiding

super keyword: used to call the parent class method from the child class
which is used to call immediately parent class method


"""

class ParentDemo:
    def printData(self):
        print("this is parent class method")

class ChildDemo:
    def updateEntry(self):
        print("this is child class method")
        super().printData()

obj = ChildDemo()
obj.updateEntry()



# class ParentClass:
#     def parentAsserts(self):
#         print("this is a parent method")
#     def buyLand(self):
#         print("buy 1000 acers of land")
#
# class ChildClass(ParentClass):
#     def childAsserts(self):
#         print("this is a child method")
#     def buyLand(self):
#         print("buy 200 acers of land")
#
# obj = ChildClass()
# obj.buyLand()
