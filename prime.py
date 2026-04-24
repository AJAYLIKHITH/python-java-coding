n=int(input("enter the number"))
c=0
num=1
while num<=n:
    for i in range(1,num+1):
        if num%i==0:
            c=c+1
    if(c==2):
        print(num)
    num=num+1
    c=0
   