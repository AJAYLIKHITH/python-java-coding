class node:
    def __init__(self,data=None,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right
class BST:
    def __init__(self,root=None):
        self.root=root
    def isempty(self):
        return self.root==None
    
    def insert(self,data):
        # n=node(data)
        # temp=self.root
        # if self.root==None:
        #     self.root=n
        # while temp!=None:
        #     if n.data<temp.data:
        #         if temp.left==None:
        #             temp.left=n
        #             temp=None
        #         else:
        #             temp=temp.left
        #     else:
        #         if temp.right==None:
        #             temp.right=n
        #             temp=None
        #         else:
        #             temp=temp.right
        self.root=self.rinsert(self.root,data)
    def rinsert(self,root,data):
        if root is None:
            return node(data)
        if data<root.data:
            root.left=self.rinsert(root.left,data)
        elif data>root.data:
            root.right=self.rinsert(root.right,data)
        return root

    def search(self,data):
        return self.rsearch(self.root,data)
    def rsearch(self,root,data):
        if root==None or root.data==data:
            return root
        if data<root.data:
            self.rsearch(root.left,data)
        else:
            self.rsearch(root.right,data)
    
    def inoder(self):
        result=[]
        self.rinorder(self.root,result)
        return result
    
    def rinorder(self,root,result):
        if root:
            self.rinorder(root.left,result)
            result.append(root.data)
            self.rinorder(root.right,result)
    
    def preorder(self):
        result=[]
        self.rpreorder(self.root,result)
        return result
    
    def rpreorder(self,root,result):
        if root:
            result.append(root.data)
            self.rpreorder(root.left,result)
            self.rpreorder(root.right,result)

    def postorder(self):
        result=[]
        self.rpostorder(self.root,result)
        return result
    
    def rpostorder(self,root,result):
        if root:
            self.rpostorder(root.left,result)
            self.rpostorder(root.right,result)
            result.append(root.data)
    
    def  minvalue(self,temp):
        # if temp.left==None:
        #     return temp.data
        # if temp:
        #     min(temp.left)

        current=temp
        while current.left is not None:
            current=current.left
        return current.data

    def maxvalue(self,temp):
    #     max=self.rmax(self.root)
    #     return max
    # def rmax(self,root):
    #     if root.right==None:
    #         return root.data
    #     self.rmax(root.right)
        
        current=temp
        while current.right is not None:
            current=current.right
        return current.data
    
    def delete(self,data):
        self.root=self.rdelete(self.root,data)
    
    def rdelete(self,root,data):
        if root is None:
            return None
        if data< root.data:
            root.left=self.rdelete(root.left,data)
        elif data>root.data:
            root.right=self.rdelete(root.right,data)
        else:
            if root.left==None:
                return root.right
            elif root.right==None:
                return root.left
            root.data=self.minvalue(root.right)
            root.right=self.rdelete(root.right,root.data)
        return root      
    
    def size(self):
        return len(self.inoder())

bt=BST()
bt.insert(50)
bt.insert(40)
bt.insert(20)
bt.insert(45)
bt.insert(70)
bt.insert(60)
bt.insert(55)
bt.insert(65)

print(bt.inoder())
bt.delete(20)
print(bt.inoder())
bt.delete(70)
print(bt.inoder())
bt.delete(60)
print(bt.inoder())
