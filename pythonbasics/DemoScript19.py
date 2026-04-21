"""
inheritance: establish relation b/w classes
parent class
child class
whatever the info we have in parent class that info is inherited by child class

human being:
father --> 1000 acers of land
chld --> does he needs to purhcase same land again ? No
childclass (parentclass)

single inheritance: one parent & one child
multilevel inheritance: grandparent, parent, child
hierarchical inheritance: one parent & multiple child
multiple inheritance: one child & multiple parent
"""

class ParentClass:
    def parentAsserts(self):
        print("this is a parent method")

class GrandParentClass():
    def grandParentAsserts(self):
        print("this is a grand parent method")

class ChildClass(ParentClass, GrandParentClass):
    def childAsserts(self):
        print("this is a child method")

obj = ChildClass()
obj.childAsserts()
obj.parentAsserts()  # AttributeError: 'ChildClass' object has no attribute 'parentAsserts'