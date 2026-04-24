from singlylinkedlist import *;
class stack(SLL):
    def __init__(self, start=None):
        super().__init__(start)
        self.count=0
    def isempty(self):
        return super().is_empty()
    
    def push(self,data):
        self.insert_st(data)
        self.count+=1
    def pop(self):
        self.count-=1
        return self.delete_st()
    
    def peek(self):
        return self.start.data
    
    def size(self):
        return self.count

    def show(self):
        return self.traverse()
    
s=stack()
s.push(1)
s.push(2)
s.push(3)
print(s.size())
print(s.peek())
print(s.show())
print(s.pop())
print(s.pop())
print(s.size())
print(s.peek())
