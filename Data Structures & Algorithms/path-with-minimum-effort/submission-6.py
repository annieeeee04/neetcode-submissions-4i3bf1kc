class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        minHeap = [(0,0,0)] #  cost, r, c
        ROW, COL = len(heights), len(heights[0])
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        visited = set()

        while minHeap:
            effort, r, c = heapq.heappop(minHeap)
            if (r,c) in visited:
                continue
            visited.add((r,c))
            if (r == ROW-1 and c == COL-1):
                return effort

            for dr, dc in directions:
                nr, nc = dr + r, dc + c
                if (nr in range(ROW) and
                    nc in range(COL) and
                    (nr, nc) not in visited):
                    diff = abs(heights[nr][nc] - heights[r][c])
                    heapq.heappush(minHeap, (max(diff, effort), nr, nc))
        