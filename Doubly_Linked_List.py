class node:
    def __init__(self,data=None,prev=None,next= None):
        self.data=data
        self.prev=prev
        self.next=next

class DLL:
    def __init__(self,start=None):
        self.start=start
        
    def isempty(self):
        if self.start==None:
            return True
        else:
            return False
        
    def insertft(self,data):
        n=node(data,None,self.start)
        if self.start==None:
            self.start=n
        else:
            temp=self.start
            temp.prev=n
            self.start=n
        
    def traverse(self):
        if self.isempty():
            return "empty"
        else:
            temp=self.start
            while temp!=None:
                print(temp.data)
                temp=temp.next
          
    def insertlt(self,data):
        n=node(data)
        if self.start==None:
            self.start=n
        else:
            temp=self.start
            while temp.next!=None:
                temp=temp.next
            temp.next=n
            n.prev=temp
    
    def search(self,data):
        if self.isempty():
            return "empty"
        temp=self.start
        while temp!=None:
            if temp.data==data:
                return temp
            temp=temp.next
        return None

    def insertafter(self,temp,data):
        n=node(data)
        if self.isempty():
            self.start=n
        else:
            t=self.search(temp)
            if t !=None:
                n.next=t.next
                t.next.prev=n
                n.prev=t
                t.next=n
    
    def deleteft(self):
        if self.isempty():
            return "empty"
        else:
            if self.start.next!=None:
                self.start.next.prev=None
            self.start=self.start.next
                
    def deletelt(self):
        if self.isempty():
            return "empty"
        else:
            temp=self.start
            if temp.next!=None:
                while temp.next!=None:
                    temp=temp.next
                temp.prev.next=None
                temp.prev=None
            else:
                self.start=None
    
    def delete_data(self,data):
        if self.isempty():
            return "empty"
        else:
            if self.start.next is None:
                if self.start.data==data:
                    self.start=None
            else:
                if self.start.data==data:
                    self.start=self.start.next
                    self.start.prev=None
                else:
                    temp=self.start
                    while temp.next is not None:
                        if temp.next.data==data:
                            temp.next=temp.next.next
                            if temp.next is not None:
                                temp.next.prev=temp
                            break
                        temp=temp.next
                 
ob=DLL()
ob.insertft(2)
ob.insertft(3)
ob.insertft(4)
ob.insertlt(9)
ob.insertlt(10)
ob.insertafter(9,12)
ob.search(10)
# ob.deletelt()
ob.delete_data(12)
ob.traverse()