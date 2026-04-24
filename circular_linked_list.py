class node:
    def __init__(self,data=None,next=None):
        self.data=data
        self.next=next
        
class CLL:
    def __init__(self,last=None):
        self.last=last
    
    def isempty(self):
        return self.last==None
    
    def insertft(self,data):
        n=node(data)
        if self.isempty():
            n.next=n
            self.last=n
        else:
            n.next=self.last.next
            self.last.next=n
    
    def insertlt(self,data):
        n=node(data)
        if self.isempty():
            self.last=n
            n.next=n
        else:
            n.next=self.last.next
            self.last.next=n
            self.last=n
     
    def search(self,data):
        if self.isempty():
            return "empty"
        else:
            if self.last.data==data:
                return self.last
            else:
                temp=self.last.next
                while temp is not self.last:
                    if temp.data==data:
                        return temp
                    temp=temp.next
    
    def insert_after(self,temp,data):
        if self.isempty():
            return "empty"
        
        elif temp!=None:
            n=node(data,temp.next)
            temp.next=n
            if temp==self.last:
                self.last=n
        
    def traverse(self):
        temp=self.last.next
        while temp!=self.last:
            print(temp.data)
            temp=temp.next
        print(temp.data)
    
    def deleteft(self):
        if self.isempty():
            return "empty"
        elif self.last.next==self.last:
            self.last=None
        else:
            self.last.next=self.last.next.next
    
    def deletelt(self):
        if self.isempty():
            return "empty"
        elif self.last.next==self.last:
            self.last=None
        else:
            temp=self.last.next
            while temp.next !=self.last:
                temp=temp.next
            temp.next=self.last.next
            self.last=temp