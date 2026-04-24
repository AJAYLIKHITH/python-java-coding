def duplicates(s):
    l=list(s)
    l.sort()
    print(l)
    i=0
    while i<=(len(l)-2):
        count=1
        while i+1<len(l) and l[i]==l[i+1]:
            count+=1
            i+=1
            
        if count>1:
            print([l[i],count])
        i+=1
        
duplicates("geeksforgeeks")
