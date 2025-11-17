class Animal:
     def __init__(self, name, age):
          self.name = name
          self.age = age

     def display(self):
          print("Animal Name:", self.name)
          print("Animal age:", self.age)

class Cat(Animal):
     def __init__(self,name,age,breed):
          super().__init__(name,age)
         
          self.breed = breed
          self.age = age
pet = Cat ("Lilly", "Siberian cat", 2)

pet.display()
