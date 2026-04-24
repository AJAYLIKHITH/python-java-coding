#User function Template for python3

class Solution:
    def querySum(self, n, arr, q, queries):
        Sum=[]
        for i in range(0,2*q,2):
            l=queries[i]
            r=queries[i+1]
            Sum.append(sum(arr[l-1:r]))
        return Sum