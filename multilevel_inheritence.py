class animal:
    def __init__(self,name,species):
        self.name=name
        self.species=species
        
    def show(self):
        print(f"name:{self.name}\nspecies:{self.species}")
        
class Dog(animal):
    def __init__(self,name,breed):
        super().__init__(name,"Dog")
        self.breed=breed
        
    def show(self):
        super().show()
        print(f"breed:{self.breed}")
        
class labrador(Dog):
    def __init__(self,name,color):
        super().__init__(name,"labrador")
        self.color=color
        
    def show(self):
        super().show()
        print(f"color:{self.color}")
    
l=labrador("tommy","white")
l.show()