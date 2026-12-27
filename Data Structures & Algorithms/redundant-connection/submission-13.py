class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges) + 1
        parents = list(range(n+1))
        rank = [0] * n

        def find(x):
            while parents[x] != x:
                parents[x] = parents[parents[x]]
                x = parents[x]
            return x
        
        def union(a, b):
            rootA, rootB = find(a), find(b)
            if rootA == rootB:
                return False
            else:
                if rank[rootA] > rank[rootB]:
                    parents[rootB] = rootA
                elif rank[rootA] < rank[rootB]:
                    parents[rootA] = rootB
                else:
                    rank[rootA] += 1
                    parents[rootB] = rootA
        
            return True
        
        for u,v in edges:
            if not union(u,v):
                return [u,v]
        