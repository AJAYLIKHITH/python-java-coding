class Math:
    def __init__(self,a):
        self.a=a
    def add(self,b):
        self.a=self.a+b
        
o=Math(4)
o.add(5)
print(o.a)

class m:
    @staticmethod
    def add(a,b):
        return a+b
result=m.add(4,5)
print(result)

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):
        if p and q is None:
            return True
        elif p or q is None:
            return False
        elif p.val!=q.val:
             return False
        return  self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
    
