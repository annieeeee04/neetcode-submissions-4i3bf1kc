class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        out = []
        candidates.sort()
        
        def backtrack(i, remaining, path):
            if remaining == 0:
                out.append(path[:])
                return
            
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                if candidates[j] > remaining: break

                path.append(candidates[j])
                backtrack(j+1, remaining-candidates[j], path)
                path.pop()
        
        backtrack(0, target, [])
        return out