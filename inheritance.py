class employee:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal
    def showdetails(self):
        print(self.name,self.sal)
    
class programmer(employee):
    def __init__(self,name,sal,program):
        super().__init__(name,sal)
        self.pro=program
    def showdetails(self):
        super().showdetails()
        print(self.pro)        
    
em=employee('aa',12000)
em.showdetails()
pr=programmer('aa',15000,'python')
pr.showdetails()