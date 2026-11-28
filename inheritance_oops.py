# inheritance >> refer to the process of child class recieving the properties of parent class

# single inheritance >> when a class has only one parent class 

class Father:
    def father_property(self):
        print("this has the father property ")


class Child(Father):
    def child_property(self):
        print("this has the child property ")

father = Father()
father.father_property()

child = Child()
child.child_property()
child.father_property()

# parents class will not have access to the property of child class but childs class will access to both

# MULTI - LEVEL INHERITANCE 

class GrandFather:
    def grand_father(self):
        print("this has the grand father property")

class Father:
    def father_property(self):
        print("this has the father property ")

class Child(Father):
    def child_property(self):
        print("this has the child property ")

father = Father()
father.father_property()

child = Child()
child.child_property()
child.father_property()

# Abstraction >> concept of hiding the complex implementaion 

# Abstract base classes 

import abc

