class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        def dfs(node):
            if node in path:
                return False
            if node in visited:
                return True
            visited.add(node)
            path.add(node)
            for nei in adj[node]:
                if not dfs(nei):
                    return False
            path.remove(node)
            return True
        
        adj = {}
        for i in range(numCourses):
            adj[i] = []
        for edge in prerequisites:
            s, d = edge
            adj[s].append(d)
        
        visited = set()
        path = set()

        for i in range(numCourses):
            if not dfs(i):
                return False
        return True
