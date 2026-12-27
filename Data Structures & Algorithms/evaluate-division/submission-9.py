class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        record = defaultdict(list)
        for (a,b), v in zip(equations, values):
            record[a].append((b,v))
            record[b].append((a, 1/v))
        
        def dfs(src, dst):
            if src not in record or dst not in record:
                return -1.0
            
            stack = [(src, 1.0)]
            visited = {src}
            while stack:
                cur, prod = stack.pop()
                if cur == dst:
                    return prod

                for nb, w in record[cur]:
                    if nb not in visited:
                        stack.append((nb, prod * w))
                        visited.add(nb)
            return -1.0
        
        return [dfs(u,v) for u,v in queries]