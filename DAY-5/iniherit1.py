from abc import ABC ,abstractmethod
class Animal(ABC):
    def sound(self):
        print("koo..kooo...koooo from animal")

class Bird(ABC):
    
    # def sound(self):
    #     # print("koo..kooo...koooo from  bird")
    #     return None

    @abstractmethod
    def fly():
        pass

class Pigeon(Bird,Animal):
    # def sound(self):
    #     print("Pigeon is speaking")
    def fly(self):
        print("Flying")

p = Pigeon()
p.sound()
p.fly()