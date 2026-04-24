n=int(input('enter the days'))
stock=[]
for i in range(n):
    val=int(input('enter the stock changing val every day'))
    stock.append(val)
min=0
for i in range(n):
    if sum(stock[0:i+1])<min:
        min=sum(stock[0:i+1])
print(min)
