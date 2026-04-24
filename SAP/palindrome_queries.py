def palQueries(s, queries):
        output=[]
        for q in queries:
            substr=s[q[0]:q[1]+1]
            if s[q[0]:q[1]+1]==substr[::-1]:
                output.append(1)
            else:
                output.append(0)
        return output