class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) <= 1:
            return [nums]
        start = nums[0]
        left = self.permute(nums[1:])
        out = []
        
        for p in left:
            for i in range(len(p)+1):
                copy_p = p.copy()
                copy_p.insert(i, start)
                out.append(copy_p)
        return out