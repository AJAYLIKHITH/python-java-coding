class Bubble_sort:
    def __init__(self,list):
        self.l=list
        
    def bubblesort(self):
        if self.l==[]:
            return None
        com=len(self.l)
        while  com!=0:
            sort=0
            for i in range(com-1):  
                if self.l[i]>self.l[i+1]:
                    sort=1
                    self.l[i],self.l[i+1]= self.l[i+1],self.l[i]
            print(com)
            if sort==0:
                break
            com-=1
        return self.l

b=Bubble_sort([24,58,11,67,92,43])
print(b.bubblesort())