#undirected graph
class Graph:
    def __init__(self):
        self.graph = []

    def creategraph(self, v):
        for i in range(1, v + 2):
            self.graph.append([])

    def addedge(self, src, dest):
        self.graph[src].append(dest)
        self.graph[dest].append(src)
    
    def removeEdge(self,src,dest):
        self.graph[src].remove(dest)
        self.graph[dest].remove(src)
    
    def dfs(self,src,visited):
        visited[src] = True
        print(src, end=" ")

        for neighbour in self.graph[src]:
            if not visited[neighbour]:
                self.dfs(neighbour, visited)

    def bfs(self,src):
        visited = []
        que = []
        
        for i in range(len(self.graph)):
            visited.append(False)
        que.append(src)
        visited[src] = True
        while len(que)!= 0:
            curr = que[0]
            del que[0]
            print(curr ,end = ' ')
            for neighbour in self.graph[curr]:
                if visited[neighbour]!= True:
                    que.append(neighbour)
                    visited[neighbour] = True

g_1 = Graph()
g_1.creategraph(6)
g_1.addedge(1, 2)
g_1.addedge(1, 6)
g_1.addedge(2, 3)
g_1.addedge(2, 5)
g_1.addedge(3, 4)
g_1.addedge(4, 5)
g_1.addedge(4, 1)
g_1.addedge(5, 6)

# g_1.dfs(1, [False,False,False,False,False,False,False] )

g_1.bfs(1)