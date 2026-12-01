class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj = {}
        for i in range(numCourses):
            adj[i] = []
        for p in prerequisites:
            s,d = p
            adj[s].append(d)
        pre = {}
        result = []
        
        def dfs(node):
            if node in pre:
                return
            pre[node] = set()
            for nei in adj[node]:
                dfs(nei)
                pre[node].add(nei)
                pre[node].update(pre[nei])
        
        for i in range(numCourses):
            dfs(i)
        
        for q in queries:
            s,d = q
            result.append(bool(d in pre[s]))

        return result