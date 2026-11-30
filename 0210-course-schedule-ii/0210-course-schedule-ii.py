class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {}
        for i in range(numCourses):
            adj[i] = []
        for p in prerequisites:
            s,d = p
            adj[s].append(d)
        
        visited = set()
        path = set()
        result = []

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
            result.append(node)
            path.remove(node)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        return result
            

        