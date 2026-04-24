class node:
    def __init__(self,data=None,prev=None,next=None):
        self.data=data
        self.prev=prev
        self.next=next

class dequeue:
    def __init__(self,r=None,f=None):
        self.r=r
        self.f=f
        self.count=0
    def isempty(self):
        return self.r==None
    
    def insert_r(self,data):
        n=node(data)
        if self.isempty():
            self.r=self.f=n
        else:
            n.next=self.r
            self.r.prev=n
            self.r=n
        self.count+=1
    def insert_f(self,data):
        n=node(data)
        if self.isempty():
            self.r=self.f=n
        else:
            n.prev=self.f
            self.f.next=n
            self.f=n
        self.count+=1
    def delete_r(self):
        if self.isempty():
            return "empty"
        if self.r==self.f:
            self.r=self.f=None
        self.data=self.r.data
        self.r=self.r.next
        self.r.prev=None
        self.count-=1
        return self.data

    def delete_f(self):
        if self.isempty():
            return "empty"
        if self.r==self.f:
            self.r=self.f=None
        else:
            self.data=self.f.data
            self.f=self.f.prev
            self.f.next=None
            self.count-=1
            return self.data
    
    def get_r(self):
        if self.isempty():
            return "empty"
        return self.r.data

    def get_f(self):
        if self.isempty():
            return "empty"
        self.data=self.r.data
        return self.f.data

    def size(self):
        if self.isempty():
            return "empty"
        return self.count

    def traverse(self):
        if self.isempty():
            return "empty"
        temp=self.r
        while(temp!=None):
            print(temp.data)
            temp=temp.next

d=dequeue()
d.insert_f(1)
d.insert_f(2)
d.insert_f(3)
d.insert_f(4)
print(d.traverse())
d.insert_r(5)
d.insert_r(6)
d.insert_r(7)
d.insert_r(8)
print(d.traverse())
print(d.delete_f())
print(d.delete_f())
print(d.traverse())
print(d.delete_r())
print(d.delete_r())
print(d.traverse())
print(d.get_f())
print(d.get_r())
print(d.size())
