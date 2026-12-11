class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        visited = set()
        ROW, COL = len(heights), len(heights[0])
        minHeap = [(0, 0, 0)]
        while minHeap:
            effort, r, c = heapq.heappop(minHeap)
            if (r,c) in visited:
                continue
            visited.add((r,c))
            if (r == ROW-1 and c == COL-1):
                return effort
            
            directions = [(r+1,c), (r-1,c), (r,c+1), (r,c-1)]
            for dr, dc in directions:
                if (dr in range(ROW) and
                    dc in range(COL) and
                    (dr,dc) not in visited):
                    diff = abs(heights[dr][dc] - heights[r][c])
                    heapq.heappush(minHeap, (max(effort, diff), dr, dc))
        