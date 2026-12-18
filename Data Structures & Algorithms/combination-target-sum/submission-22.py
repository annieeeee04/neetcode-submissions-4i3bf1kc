class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        out = []
        def backtrack(i, remaining, path):
            if remaining == 0:
                out.append(path[:])
                return
            if remaining < 0:
                return
            
            for j in range(i, len(nums)):
                path.append(nums[j])
                backtrack(j, remaining - nums[j], path)
                path.pop()
        
        backtrack(0, target, [])
        return out