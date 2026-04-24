class node:
    def __init__(self,data=None,next=None):
        self.data=data
        self.next=next
        
class queue:
    def __init__(self,queue=None):
        self.queue=queue
        self.count=0
    def isempty(self):
        return self.queue==None
    
    def enqueue(self,data):
        n=node(data,self.queue)
        self.queue=n
        self.count=self.count+1
    
    def dequeue(self):
        if self.isempty():
            return "empty"
        temp=self.queue
        while(temp.next.next!=None):
            temp=temp.next
        temp.next=None
        self.count=self.count-1
    
    def get_rare(self):
        if self.isempty():
            return "empty"
        return self.queue.data
    
    def get_front(self):
        if self.isempty():
            return "empty"
        temp=self.queue
        while(temp.next!=None):
            temp=temp.next
        return temp.data
    
    def size(self):
        return self.count
    
    def show(self):
        temp=self.queue
        while(temp!=None):
            print(temp.data)
            temp=temp.next
    
q=queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
print(q.get_front())
print(q.get_rare())
print(q.show())
print(q.size())
q.dequeue()
q.dequeue()
print(q.show())
print(q.size())
print(q.get_front())
print(q.get_rare())
