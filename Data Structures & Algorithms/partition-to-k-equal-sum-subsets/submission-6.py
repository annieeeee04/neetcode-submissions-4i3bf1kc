class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if total % k == 1:
            return False
        
        target = total // k
        subset = [0] * k
        nums.sort(reverse = True)
        
        def backtrack(i):
            if i == len(nums):
                return True
            
            seen = set()
            x = nums[i]
            for j in range(k):
                if subset[j] in seen:
                    continue
                seen.add(subset[j])

                if subset[j] + x <= target:
                    subset[j] += x
                    if backtrack(i+1): return True
                    subset[j] -= x
            return False
        
        return backtrack(0)