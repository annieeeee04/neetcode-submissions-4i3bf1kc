# Time: O(n log n)
# Space: O(n)
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        count = Counter(hand)
        for x in sorted(hand): # smallest value first
            c = count[x]
            if c > 0:
                for n in range(x, x + groupSize):
                    # 按值从小到大处理，最小的牌只能是一组的开头；
                    # 一次性用掉 c 组（c = x 剩余张数），
                    # 后面的每个数都要有至少 c 张
                    if count.get(n,0) < c:
                        return False
                    count[n] -= 1
        return True