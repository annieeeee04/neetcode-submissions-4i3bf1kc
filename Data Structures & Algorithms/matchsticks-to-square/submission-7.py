class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if total % 4 != 0:
            return False

        target = total // 4
        subset = [0] * 4
        matchsticks.sort(reverse=True)

        def backtrack(i):
            if i == len(matchsticks):
                return True
            
            stick = matchsticks[i]
            seen = set()
            for j in range(4):
                if subset[j] in seen:
                    continue
                seen.add(subset[j])

                if subset[j] + stick <= target:
                    subset[j] += stick
                    if backtrack(i+1):
                        return True
                    subset[j] -= stick

            return False
    
        return backtrack(0)