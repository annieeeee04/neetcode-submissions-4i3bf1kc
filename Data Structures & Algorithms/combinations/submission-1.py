class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        out = []
        def backtrack(i, remaining, path):
            if remaining == 0:
                out.append(path[:])
                return
            
            for j in range(i, n+1):
                path.append(j)
                backtrack(j+1, remaining-1, path)
                path.pop()
                
        backtrack(1, k, [])
        return out