class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        count = Counter(hand)
        for x in sorted(hand):
            c = count[x]
            if c > 0:
                for n in range(x, x + groupSize):
                    if count.get(n,0) < c:
                        return False
                    count[n] -= 1
        return True