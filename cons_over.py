class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def show(self):
        print(self.name,self.id)
class Programmer(Employee):
    def __init__(self,name,id,lang):
        super().__init__(name,id)
        self.lang=lang
    def show(self):
        super().show();print(self.lang)

p=Programmer("ajay",8,"python")
p.show()
    