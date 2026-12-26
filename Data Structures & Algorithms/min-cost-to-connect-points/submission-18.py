class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        heap = [(0, 0)]
        visited = set()
        res = 0

        while heap:
            cost, cur = heapq.heappop(heap)
            if cur in visited:
                continue
            visited.add(cur)
            res += cost

            for i in range(len(points)):
                if i not in visited:
                    extra = (abs(points[cur][0] - points[i][0]) + 
                            abs(points[cur][1] - points[i][1]))
                    heapq.heappush(heap, (extra, i))
        
        return res