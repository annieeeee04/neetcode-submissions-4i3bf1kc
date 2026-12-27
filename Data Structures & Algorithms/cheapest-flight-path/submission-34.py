class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for u,v,p in flights:
            graph[u].append((v, p))

        cache = {}
        
        def dfs(node, stops):
            if node == dst:
                return 0
            if stops == 0:
                return float('inf')
            if (node, stops) in cache:
                return cache[(node, stops)]
            
            best = float('inf')
            for nb, p in graph[node]:
                res = dfs(nb, stops-1)
                if res != float('inf'):
                    best = min(best, res + p)

            cache[(node, stops)] = best
            return cache[(node, stops)]
        
        out = dfs(src, k+1)
        return out if out != float('inf') else -1