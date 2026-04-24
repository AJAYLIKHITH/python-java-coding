class selection_sort:
    def __init__(self,list):
        self.l=list
        
    def selection_sort(self):
        if self.l==[]:
            return None
        for i in range(len(self.l)-1):
            min=i
            for j in range(i+1,len(self.l)):
                if self.l[min]>self.l[j]:
                    min=j
            self.l[i],self.l[min]=self.l[min],self.l[i]
        return self.l

s=selection_sort([38,90,47,69,52,88,71,18,20])
print(s.selection_sort())