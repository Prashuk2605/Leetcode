class Solution:
    def longestCycle(self, edges: list[int]) -> int:
        n = len(edges)
        visited = [0]*n
        path_visited = [0]*n
        self.max_cycle = -1

        for i in range(n):
            if visited[i] == 0:
                self.dfs(i,edges,visited,path_visited)

        return self.max_cycle

    def dfs(self,node,edges,visited,path_visited):
        visited[node] = 1
        path_visited[node] = 1

        nei = edges[node]
        if nei != -1:
            if visited[nei] == 0:
                self.dfs(nei,edges,visited,path_visited)
            else:
                if path_visited[nei] == 1:
                    count = 1
                    curr = edges[nei]
                    while curr != nei:
                        count += 1
                        curr = edges[curr]
                    self.max_cycle = max(self.max_cycle,count)
        path_visited[node] = 0

        