class graph():
    def __init__(self,ver_count):
        self.ver_count=ver_count
        self.ajd_matrix=[[0]*ver_count for i in range(ver_count)]
    
    def add_edge(self,u,v,weight=1):
        if 0<=u<self.ver_count and 0<=v<self.ver_count:
            self.ajd_matrix[u][v]=weight
            self.ajd_matrix[v][u]=weight
        
    def remove_edge(self,u,v):
        if 0<=u<self.ver_count and 0<=v<self.ver_count:
            self.ajd_matrix[u][v]=0
            self.ajd_matrix[v][u]=0
        
    def has_edge(self,u,v):
        if 0<=u<self.ver_count and 0<=v<self.ver_count:
            if self.ajd_matrix[u][v]!=0:
                return "has edge"
            return "has no edge"
    
    def prt_matrix(self):
        # for i in self.ajd_matrix:
        #     print(i)
        for i in range(len(self.ajd_matrix)):
            for j in range(len(self.ajd_matrix)):
                print(self.ajd_matrix[i][j],end=' ')
            print('\n')
        
    def BFS(self,src):
            self.v=[False]*self.ver_count
            self.q=[]
            self.q.insert(0,src)
            self.v[src]=True
            while self.q!=[]:
                n=self.q.pop()
                print(n)
                for u in range(len(self.ajd_matrix)):
                    if self.ajd_matrix[u][n]!=0:
                        if self.v[u]==False:
                            self.q.insert(0,u)
                            self.v[u]=True
    
    def DFS(self,src):
            self.v=[False]*self.ver_count
            self.s=[]
            self.s.append(src)
            self.v[src]=True
            while self.s!=[]:
                n=self.s.pop()
                print(n)
                for u in range(len(self.ajd_matrix)):
                    if self.ajd_matrix[u][n]!=0:
                        if self.v[u]==False:
                            self.s.append(u)
                            self.v[u]=True
g=graph(5)
g.add_edge(0,1)
g.add_edge(1,2)
g.add_edge(2,3)
g.add_edge(3,4)
g.add_edge(0,2)
g.add_edge(1,4)
print(g.has_edge(0,1))
print(g.has_edge(1,2))
print(g.has_edge(2,3))
print(g.has_edge(3,4))
g.prt_matrix()
g.BFS(0)
g.DFS(0)



