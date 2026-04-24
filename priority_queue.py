class priority_q:
    def __init__(self):
        self.pq=[]
    
    def isempty(self):
        return self.pq==[]
    
    def push(self,data,pri):
        if self.isempty():
            self.pq.append([data,pri])
        else:
            i=0
            while i<len(self.pq) and self.pq[i][1]<=pri:
                i+=1
            self.pq.insert(i,[data,pri])
    
    def pop(self):
        if self.isempty():
            return "empty"
        return self.pq.pop(0)
    def size(self):
        return len(self.pq)
pq=priority_q()
pq.push("a",1)
pq.push("b",2)
pq.push("c",3)
pq.push("d",4)
pq.push("e",6)
pq.push("f",5)

while not pq.isempty():
    print(pq.pop())      