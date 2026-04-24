str1='###ajay\n###game'
str2='';
count=0
for i in str1:
    if i=='#':
        count+=1
        str2+=str(count)+'.'
    elif i=='\n':
        count=0
        str2+='\n'
    else:
        str2+=i
print(str2)