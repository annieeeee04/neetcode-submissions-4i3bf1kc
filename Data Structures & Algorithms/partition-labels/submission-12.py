class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIdx = {}
        for i, key in enumerate(s):
            lastIdx[key] = i
        
        out = []
        l = 0
        last = 0
        while l < len(s):
            for i in range(l, len(s)):
                last = max(last, lastIdx[s[i]])
                if i == last:
                    out.append(last - l + 1)
                    l = last + 1
                    break
        return out