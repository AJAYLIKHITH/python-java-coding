class queue:
    def __init__(self):
        self.queue=[]
    
    def isempty(self):
        return self.queue==[]
    
    def enqueue(self,data):
        self.queue.insert(0,data)
    
    def dequeue(self):
        if self.isempty():
            raise IndexError("empty")
        else:
            self.queue.pop()
    
    def get_rare(self):
        if self.isempty():
            raise IndexError("empty")
        else:
            return queue[0]

    def get_front(self):
        if self.isempty():
            raise IndexError("empty")
        else:
            return queue[-1]
    
    def size(self):
        if self.isempty():
            raise IndexError("empty")
        else:
            return len(self.queue)
    def show(self):
        print(self.queue)

q=queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
print(q.show())
print(q.size())
q.dequeue()
q.dequeue()
print(q.show())
