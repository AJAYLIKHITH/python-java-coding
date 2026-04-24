class insertion_sort:
    def __init__(self,list):
        self.l=list
        
    def insertion_sort(self):
        if self.l==[]:
            return None
        for i in range(1,len(self.l)):
            v=self.l[i]
            for j in reversed(range(i)):
                if self.l[j]>v:
                    self.l[j+1]=self.l[j]
                    self.l[j]=v
        return self.l

ins=insertion_sort([50,20,37,91,64,18,43,59,72,81])
print(ins.insertion_sort())