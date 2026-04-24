class node:
        def __init__(self,data=None,next=None):
            self.data=data
            self.next=next
class SLL:
    def __init__(self,start=None):
        self.start=start
    
    def is_empty(self):
        if self.start==None:
            return True
        else:
            return False
    def insert_st(self,data):
        n=node(data,self.start)
        self.start=n
    
    def insert_lt(self,data):
        n=node(data)
        if self.is_empty():
            self.start=n
        else:
            temp=self.start
            while temp.next !=None:
                temp=temp.next
            temp.next=n
            
    def delete_st(self):
        if self.is_empty():
            return "empty"
        else:
            temp=self.start
            self.start=temp.next
            temp.next=None
            return temp.data
    
    def delete_lt(self):
        if self.is_empty():
            return "empty"
        else:
            temp=self.start
            while temp.next.next != None:
                temp=temp.next
            self.data=temp.next.data
            temp.next=None
            return self.data
    
    def traverse(self):
        if self.is_empty():
            print("list is empty")
        else:
            temp=self.start
            while temp!=None:
                print(temp.data)
                temp=temp.next
    
    def search(self,data):
        if self.is_empty():
            return "empty"
        else:
            temp=self.start
            while temp!=None:
                if temp.data==data:
                    return temp
                temp=temp.next
            return None
    
    def insert_after(self,temp,data):
        if temp is not None:
            n=node(data,temp.next)
            temp.next=n
            
    def delete(self,data):
        if self.is_empty():
            return "empty"
        elif self.start.next is None:
            if self.start.data==data:
                self.start=None
        else:
            temp=self.start
            if temp.data == data:
                self.start = temp.next
            else:   
                while temp.next is not None:
                    if temp.next.data==data:
                        temp.next=temp.next.next
                        break
                    temp=temp.next
    # def __iter__(self):
if __name__=='__main__':            
    obj=input("enter the object")
    d=int(input("enter the data to start with sll"))
    obj=SLL(d)
    t=1
    while(t==1):
        print("1.insert start\n2.insert last\n3.delete start\n4.delete last\n5.show elements\n6.search\n7.insert after")
        ch=int(input("enter your choice"))
        if ch==1:
            data=int(input("enter data to insert"))
            obj.insert_st(data)
        elif ch==2:
            data=int(input("enter data to insert"))
            obj.insert_lt(data)
        elif ch==3:
            print("the item deleted is ",obj.delete_st())
        elif ch==4:
            print("the item deleted is ",obj.delete_lt())
        elif ch==5:
            obj.traverse()
        elif ch==6:
            d=int(input("enter the data to search"))
            obj.search(d)
        elif ch==7:
            d=int(input("enter the data to insert"))
            temp=int(input("enter the reference"))
            obj.insert_after(obj.search(temp),d)
        else:
            print("enter valid choice")
        t=int(input("do you want to continue click(1) or click(0)"))

#stack class using SLL
# class Stack:
#     def __init__(self):
#         self.stack=SLL()

#     def isempty(self):
#         return self.stack.is_empty()
    
#     def push(self,data):
#         self.stack.insert_lt(data)
    
#     def pop(self):
#         if self.isempty():
#             return "empty"
#         return self.stack.delete_lt()
    
#     def peek(self):
#         if self.isempty():
#             return "empty"
#         temp=self.stack.start
#         while temp.next is not None:
#             temp=temp.next
#         return temp.data

#     def size(self):
#         temp=self.stack.start
#         c=0
#         while temp is not None:
#             c=c+1
#             temp=temp.next
#         return c
    
# st=Stack()
# st.push(2)
# st.push(3)
# st.push(4)
# print(st.peek())
# print(st.size())
# print(st.pop())
# print(st.size())
# print(st.peek())
