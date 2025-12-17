# ABC = abstract base class we need to import
# It may contain abstract methods (methods without implementation) as well as regular methods (with implementation).
# It is blueprint for other class 


from abc import ABC, abstractmethod

class Computer(ABC): #abstract class
    @abstractmethod
    def process(self): #abstract method
        pass
        

# An abstract method is a method that is declared but has no implementation in the abstract class. Subclasses must override it to provide functionality.

class Laptop(Computer): # Subclass
    
    def process(self): # Implementation of abstract method
        print("hii Laptop")
        # return super().process()

com1 = Laptop()
com1.process()
# print(com.process())