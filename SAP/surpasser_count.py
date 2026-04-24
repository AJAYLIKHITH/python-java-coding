class Solution:
    def findSurpasser(self, arr):
        n=len(arr)
        res=[]
        for i in range(n):
            great=0
            for j in range(i+1,n):
                if arr[i]<arr[j]:
                    great+=1
            res.append(great)
        return res