l=[]
t=1
def add(data):
    l.append(data)
def remove():
    if(l==[]):
        print("empty")
    else:
        l.pop()
def show():
    print(l)
while t==1:
    print("1.add\n2.remove\n3.show")
    ch=int(input("enter your choice"))
    if ch==1:
        d=int(input("enter data"))
        add(d)
    elif ch==2:
        remove()
        print("element removed")
    elif ch==3:
        show()
    else:
        print("please enter valid choise")
    t=int(input("to continue press 1\n to exit press 0"))
    
    
        