class vector:
    def __init__(self,x,y,z):
        self.x=x
        self.y=y
        self.z=z
    def __add__(self1,self2):
        return vector(self1.x+self2.x,self1.y+self2.y,self1.z+self2.z)
    def __str__(self):
        return f"{self.x}i+{self.y}j+{self.z}k"
v1=vector(1,5,8)
print(v1)
v2=vector(2,6,7)
print(v2)
print(v1+v2)
         