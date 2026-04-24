class stack:
    def __init__(self):
        self.stack=[]
        
    def push(self,data):
        self.stack.insert(0,data)
        return data
    def pop(self):
        if self.isempty():
            return "empty"
        else:
           return self.stack.pop(0)
    
    def peek(self):
        if self.isempty():
            return "empty"
        else:
            return self.stack[0]
    
    def isempty(self):
        return self.stack==[]

    def size(self):
        return len(self.stack)
    
if __name__=="__main__":
    print("stack")
    st=input("enter the name of the stack\n")
    st=stack()
    ch=1
    while(ch==1):
        op=int(input("enter the options\n1.push\n2.pop\n3.peek\n4.size\n5.isempty"))
        if op==1:
            data=int(input("enter the data"))
            print(f"data pushed is{st.push(data)}")
        elif op==2:
            print(f"data popped is{st.pop()}")
        elif op==3:
            print(f"peek of stack is{st.peek()}")
        elif op==4:
            print(f"size of stack is{st.size()}")
        elif op==5:
            print(f"stack is empty:{st.isempty()}")
        else:
            print("enter the correct option")
        ch=int(input("do you want to continue if yes press 1 or else press 0"))
    print("thank you!!")