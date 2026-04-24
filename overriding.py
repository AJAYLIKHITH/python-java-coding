class square:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def area(self):
        return self.x*self.y
class circle(square):
    def __init__(self,r):
        self.r=r
        super().__init__(r,r)
    def area(self):
        return 3.14*super().area()
s=square(4,5)
print(s.area())
c=circle(3)
print(c.area())