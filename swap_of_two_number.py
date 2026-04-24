a=3
b=5
#method 1(temp)
temp=a
a=b
b=temp
print(a,b)
a=3
b=5
#method 2(+,-)
a=a-b
b=a+b
a=b-a
print(a,b)
a=3
b=5
#method 3(EXor"^")
a=a^b
b=a^b
a=a^b
print(a,b)
a=3
b=5
#method 4(,)
a,b=b,a
print(a,b)
