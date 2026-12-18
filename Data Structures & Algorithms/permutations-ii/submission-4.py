class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        out = []
        n = len(nums)
        count = Counter(nums)
        path = []

        def backtrack():
            if len(path) == n:
                out.append(path[:])
            
            for x in count:
                if count[x] > 0:
                    count[x] -= 1
                    path.append(x)
                    backtrack()
                    path.pop()
                    count[x] += 1
        
        backtrack()
        return out
                