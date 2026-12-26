class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, t in times:
            graph[u].append((v, t))
        
        heap = [(0, k)]
        visited = set()
        time = 0

        while heap:
            cost, cur = heapq.heappop(heap)
            if cur in visited:
                continue
            visited.add(cur)
            time = cost

            for nb, extra in graph[cur]:
                if nb not in visited:
                    heapq.heappush(heap, (extra + cost, nb))
        return time if len(visited) == n else -1
