# def maxArea(height):
#     max=0
#     for i in range(0, len(height)):
#         for j in reversed(range(len(height),i+1)):
#             if i < j:
#                 v = (height[i])**2
#             elif j < i:
#                 v = (height[j])**2
#             if v > max:
#                 max = v
#     return max

# print(maxArea([1,8,6,2,5,4,8,3,7]))

# ------ factorial----#
def fact(n):
    if n==0 or n==1:
        return 1
    return n * fact(n-1)
    
print(fact(5))
#----fibonnaci number---#
def fibo(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibo(n-1)+fibo(n-2)
#----fibonnaci series---#
def fibo(n):
    a,b=0,1
    c=1
    while c<=n:
        print(a,end=' ')
        a,b=b,a+b
        c+=1
fibo(5)
#---n natural numbers---#
def natu(n):
    if n>0:
        natu(n-1)
        print(n)  
natu(5)
#---n natural numbers in reverse order---#
def natu(n):
    if n>0:
        print(n)
        natu(n-1)
natu(5)
#-- first n odd numbers--#
def odd(n):
    if n>0:
        odd(n-1)
    if n>0 and n%2!=0:
        print(n)
    # if n>0:
    #     odd(n-1) for reverse order
odd(5)
