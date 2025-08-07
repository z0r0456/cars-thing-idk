class Vehicle:
    def __init__(self, make, model, color):
        self.make = make
        self.model = model
        self.color = color
    
    def start_engine(self):
        raise NotImplementedError("This method should be overridden in subclass")
    
    def drive(self):
        raise NotImplementedError("This method should be overridden in subclass")

class BMW(Vehicle):
    def start_engine(self):
        print(f"The {self.color} {self.make} {self.model} starts with a roar!")
        
    def drive(self):
        print(f"The {self.make} {self.model} speeds down the road!")

class Ferrari(Vehicle):
    def start_engine(self):
        print(f"The {self.color} {self.make} {self.model} starts with a purr!")
        
    def drive(self):
        print(f"The {self.make} {self.model} zooms past with a roar!")

# Example usage
bmw = BMW("BMW", "M3", "blue")
ferrari = Ferrari("Ferrari", "488", "red")

print("BMW:", bmw.__class__.__name__)
print("Ferrari:", ferrari.__class__.__name__)

bmw.start_engine()
bmw.drive()

ferrari.start_engine()
ferrari.drive()