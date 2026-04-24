def missing(arr):
    mx=max(arr)
    miss=[]
    for i in range(1,mx+1):
        if i not in arr:
            miss.append(i)
        
    return miss
print(missing([1,3,5,8,6,3]))