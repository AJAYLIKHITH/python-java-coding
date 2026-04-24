n=int(input('enter the no'))
l=[[0]*n for i in range(n)]
for i in range(n):
    for j in range(n):
        d=int(input("enter the data"))
        l[i][j]=d

for i in l:
    print(i)
    
#=== o r ====#
l=[]
for i in range(n):
    r=[]
    for j in range(n):
        d=int(input("enter the data"))
        r.append(d)
    l.append(r)
for i in l:
     print(i)

#----map----#
l=[1,2,3,4]
def square(i):
    return i**2
sq=map(square,l)
print()