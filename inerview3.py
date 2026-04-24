# #n number of odd numbers--#
# def odd(n):
#     if n>0:
#         odd(n-1)
#         print(2*n-1,end=' ')
    
# #--n numbers of even numbers--#
# def even(n):
#     if n>0:
#         even(n-1)
#         print(n*2,end=' ')
        
# #--sum of n natural numbers--#

# def sumnatu(n):
#     if n==1:
#         return 1
#     return n+sumnatu(n-1)

# print(sumnatu(5))
# #--sum of n even numbers==#
# def even(n):
#     if n==0:
#         return 0
#     elif n>0:
#         return (2*n)+even(n-1)
# print(even(10))
# #--sum of n odd numbers--#
# def odd(n):
#     if n==0:
#         return 0
#     elif n>0:
#         return (2*n-1)+odd(n-1)
# print(odd(5))
#--sum of squares of first n natural number--#
def square(n):
    if n==1:
        return 1
    else:
        return (n**2)+square(n-1)
print(square(5))

