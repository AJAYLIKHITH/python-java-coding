def longestPalindrome(s, t):
        ssub=['']
        tsub=['']
        l=[]
        max=0
        for i in range(len(s)):
            ssub.append(s[i])
            for j in range(i+1,len(s)):
                ssub.append(s[i:j+1])
        for i in range(len(t)):
            tsub.append(t[i])
            for j in range(i+1,len(t)):
                tsub.append(t[i:j+1])
        for i in ssub:
            for j in tsub:
                l.append(i+j)
        for i in l:
            if i==i[::-1]:
                if len(i)>max:
                    max=len(i)
        return max
print(longestPalindrome("a","a"))
