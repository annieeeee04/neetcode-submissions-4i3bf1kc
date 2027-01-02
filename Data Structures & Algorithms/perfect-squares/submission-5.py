class Solution:
    def numSquares(self, n: int) -> int:
        squares = [k * k for k in range(int(n ** 0.5), 0, -1)]
        dp = [float('inf')] * (n+1)
        dp[0] = 0

        for s in squares:
            for i in range(s, n+1):
                dp[i] = min(dp[i], dp[i-s] + 1)

        return dp[n]
        