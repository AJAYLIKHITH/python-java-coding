l=[]
n=int(input("enter the no of elements"))
for i in range(n):
    val=int(input("enter the element"))
    l.append(val)
# max=l[0]
# for i in range(1,n):
#     if l[i]>max:
#         max=l[i]
count=0
for i in range(n-2):
    if l[i]+l[i+2]==l[i+1]:
        count+=1
print(count)