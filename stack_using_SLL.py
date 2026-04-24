from singlylinkedlist import *;
class Stack:
    def __init__(self):
        self.stack=SLL()

    def isempty(self):
        return self.stack.is_empty()
    
    def push(self,data):
        self.stack.insert_lt(data)
    
    def pop(self):
        if self.isempty():
            return "empty"
        return self.stack.delete_lt()
    
    def peek(self):
        if self.isempty():
            return "empty"
        temp=self.stack.start
        while temp.next is not None:
            temp=temp.next
        return temp.data

    def size(self):
        temp=self.stack.start
        c=0
        while temp is not None:
            c=c+1
            temp=temp.next
        return c
    
st=Stack()
st.push(2)
st.push(3)
st.push(4)
print(st.peek())
print(st.size())
print(st.pop())
print(st.size())
print(st.peek())