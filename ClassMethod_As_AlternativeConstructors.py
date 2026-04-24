class Employee:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal
    
    @classmethod
    def formstr(cls,string):
        return cls(string.split("-")[0],string.split("-")[1])
    def show(self):
        print(f"name of Employee is {self.name} with salary {self.sal}")
    @staticmethod
    def add(a,b):
        print(a+b)    
e1=Employee.formstr("ajay-200000")
e1.show()
e1.add(4,5)