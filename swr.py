import random
ch=int(input("enter your choise(0 for snake|1 for water|2 for gun)\n"))
cm=random.randint(0,2)
print(cm)
def game(user,r):
    if user==r:
        return 0
    elif user==0 and r==1:
        return 1
    elif user==0 and r==2:
        return -1
    elif user==1 and r==0:
        return -1
    elif user==1 and r==2:
        return 1
    elif user==2 and r==0:
        return 1
    elif user==2 and r==1:
        return -1
result=game(ch,cm)
if result==1:
    print("You win!..")
elif result==0:
    print("Draw..")
else:
    print("you lose!..")
    