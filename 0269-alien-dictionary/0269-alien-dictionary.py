class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c: set() for word in words for c in word}

        for i in range(len(words) - 1):
            a, b = words[i], words[i+1]
            min_len = min(len(a), len(b))
            if len(a) > len(b) and a[:min_len] == b:
                return ""
            
            for j in range(min_len):
                ca, cb = a[j], b[j]
                if ca != cb:
                    adj[ca].add(cb)
                    break

        visited = set()
        path = set()
        result = []
        
        def dfs(c):
            if c in path:
                return True
            if c in visited:
                return False
            
            visited.add(c)
            path.add(c)
            for nei in adj[c]:
                if dfs(nei):
                    return True
            path.remove(c)
            result.append(c)
            return False
        
        for c in adj:
            if dfs(c):
                return ""


        result.reverse()
        return "".join(result)

