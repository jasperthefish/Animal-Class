# Write a program to implement abstraction on animal class (base class). 
# The abstract method will be move that is for displaying what subclasses can do.


from abc import ABC, abstractmethod

class animal(ABC):
    def sound(self):
        pass

class bird(animal):
    def sound(self):
        print("chirp")

bird1 = bird()
bird1.sound()