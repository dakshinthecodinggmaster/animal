# # Write a program to implement abstraction on animal class (base class).
#  The abstract method will be move will display what subclasses can do. 
# Subclasses can be something like - Human, Dog.

from abc import ABC,abstractmethod

class animal(ABC):
    @abstractmethod
    def move(self):
        pass
class kitty(animal):
    def move(self):
        print("the kitty cat moved")


k=kitty()
k.move()