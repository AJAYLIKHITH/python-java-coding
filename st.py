def missingCharacters(s):
    j=0
    l=['0','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    for i in l:
        for j in s:
            if i==j:
                continue
            else:
                st=" ".join(i)
    return st
print(missingCharacters("123abc"))