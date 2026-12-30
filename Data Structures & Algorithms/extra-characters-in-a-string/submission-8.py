class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        head = TrieNode()

        for w in dictionary:
            cur = head
            for ch in w:
                if ch not in cur.children:
                    cur.children[ch] = TrieNode()
                cur = cur.children[ch]
            cur.end = True
        
        n = len(s)
        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        for i in range(n-1, -1, -1):
            dp[i] = 1 + dp[i+1]
            cur = head
            for j in range(i, n):
                if s[j] not in cur.children:
                    break
                cur = cur.children[s[j]]
                if cur.end:
                    dp[i] = min(dp[i], dp[j+1])
        
        return dp[0]