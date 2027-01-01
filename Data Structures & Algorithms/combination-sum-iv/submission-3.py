class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        cache = {}

        def dfs(remains):
            if remains == 0:
                return 1
            
            if remains in cache:
                return cache[remains]
            
            total = 0
            for n in nums:
                if n <= remains:
                    total += dfs(remains - n)
            cache[remains] = total
            return cache[remains] 
        
        return dfs(target)