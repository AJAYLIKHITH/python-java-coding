class parent:
    def add(self,a,b):
        self.r=a+b
        return self.r
class child(parent):
    def add(self,a,b):
        print(super().add(a,b))
        self.sub=a-b
        return self.sub

c=child()
print(c.add(4,3))
