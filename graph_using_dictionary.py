class graph:
    def __init__(self,ver_count):
        self.ver_count=ver_count
        self.ajd_matrix={edge:[] for i in range(ver_count)}
    
    def add_edge(self,u,v,weight=1):
        if 0<=u<self.ver_count and 0<=v<self.ver_count:
            self.ajd_matrix[u].append((v,weight))
            self.ajd_matrix[v].append((u,weight))
        
    def remove_edge(self,u,v):
        if 0<=u<self.ver_count and 0<=v<self.ver_count:
            self.ajd_matrix[u]=[(v,weight) for ver,weight in self.ajd_matrix if ver!=v]
            self.ajd_matrix[v]=[(u,weight) for ver,weight in self.ajd_matrix if ver!=u]
        
    def has_edge(self,u,v):
        if 0<=u<self.ver_count and 0<=v<self.ver_count:
            if self.ajd_matrix[u]==()
                return "has edge"
            return "has no edge"
    
    def prt_matrix(self):
        # for i in self.ajd_matrix:
        #     print(i)
        for i in range(len(self.ajd_matrix)):
            for j in range(len(self.ajd_matrix)):
                print(self.ajd_matrix[i][j],end=' ')
            print('\n')
        
g=graph(5)
g.add_edge(0,1,1)
g.add_edge(1,2,2)
g.add_edge(2,3,3)
g.add_edge(3,4,4)
g.add_edge(0,2,6)
g.add_edge(2,3,7)
g.add_edge(1,4,8)
print(g.has_edge(0,1))
print(g.has_edge(1,2))
print(g.has_edge(2,3))
print(g.has_edge(3,4))
g.prt_matrix()




