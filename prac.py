n=int(input("enter the no of ppl"))
time=int(input("enter the time"))
i=1
while(time!=0):
    if i!=n:
        i=i+1
        print(i)
    else:
        i=i-1
        print(i)
    time=time-1


