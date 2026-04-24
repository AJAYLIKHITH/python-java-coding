def isArraySpecial(nums ,queries):
    res=[]
    c=False
    for i in range(len(queries)):
        j=queries[i][0]
        k=queries[i][1]
        sub=nums[j:k+1]
        for a in range(0,len(sub)-1):
            if(a==len(sub)):
                break
            if (sub[a]%2==0) and (sub[a+1]%2==0) or (sub[a]%2!=0) and (sub[a+1]%2!=0):
                c=False
            else:
                c=True
        if c==True:
            res.append('true')
        else:
            res.append('false')
    return res
print(isArraySpecial(nums = [3,4,1,2,6], queries = [[0,4]]))