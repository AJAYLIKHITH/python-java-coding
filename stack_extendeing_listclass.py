class Stack(list):
    def isempty(self):
        return self==[]
    
    def push(self,data):
        self.append(data)
        
    def pop(self):
        if self.isempty():
            raise IndexError("empty")
        else:
            return super().pop()

    def peek(self):
        if self.isempty():
            raise IndexError("empty")
        else:
             return self[-1]
    
    def size(self):
        return len(self)
    #to ristrict the use of insert method
    #first way override insert method
    def  insert(self,index,data):
        raise AttributeError("No attribute 'insert' in stack obj")
    #second way
    # def insert(self,index,data):
    #     if __name__=="__main__":
    #             raise AttributeError("no attribute insert in stack instances")
st=Stack()
st.push(1)
st.insert(1,3)
         