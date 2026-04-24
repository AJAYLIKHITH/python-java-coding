class dequeue:
    def __init__(self):
        self.dequeue=[]
    
    def isempty(self):
        return self.dequeue==[]
    
    def insert_r(self,data):
        self.dequeue.insert(0,data)
        
    def insert_f(self,data):
        self.dequeue.append(data)
        
    def delete_r(self):
        if self.isempty():
            return "empty"
        return self.dequeue.pop(0)
    
    def delete_f(self):
        if self.isempty():
            return "empty"
        return self.dequeue.pop()
    
    def get_r(self):
        if self.isempty():
            return "empty"
        return self.dequeue[0]
    
    def get_f(self):
        if self.isempty():
            return "empty"
        return self.dequeue[-1]

    def size(self):
        if self.isempty():
            return "empty"
        return len(self.dequeue)
    def show(self):
        return print(self.dequeue)
d=dequeue()
d.insert_f(1)
d.insert_f(2)
d.insert_f(3)
d.insert_f(4)
print(d.show())
d.insert_r(5)
d.insert_r(6)
d.insert_r(7)
d.insert_r(8)
print(d.show())
print(d.delete_f())
print(d.delete_f())
print(d.show())
print(d.delete_r())
print(d.delete_r())
print(d.show())
print(d.get_f())
print(d.get_r())
print(d.size())