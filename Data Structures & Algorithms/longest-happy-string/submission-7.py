class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        record = {'a':a, 'b':b, 'c':c} 
        maxHeap = []
        for key, cnt in record.items():
            if cnt != 0:
                maxHeap.append([-cnt, key])
        heapq.heapify(maxHeap)
        out = ''

        while maxHeap:
            cnt1, char1 = heapq.heappop(maxHeap)
            if len(out) > 1 and out[-1] == out[-2] == char1:
                if not maxHeap:
                    return out
                cnt2, char2 = heapq.heappop(maxHeap)
                out += char2
                cnt2 += 1
                if cnt2 < 0:
                    heapq.heappush(maxHeap, [cnt2, char2])
                heapq.heappush(maxHeap, [cnt1, char1])
            else:
                out += char1
                cnt1 += 1
                if cnt1 < 0:
                    heapq.heappush(maxHeap, [cnt1, char1])
        return out
                