class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        minHeap = [(0, src, k+1)] # cost_so_far, node, stops_left
        graph = defaultdict(list)
        for u,v,p in flights:
            graph[u].append((v, p))
        visited = set()

        while minHeap:
            cost_so_far, node, stops_left = heapq.heappop(minHeap)
            if (node, stops_left) in visited:
                continue
            if node == dst:
                return cost_so_far

            if stops_left == 0:
                continue

            visited.add((node, stops_left))

            for nb, extra in graph[node]:
                if (nb, stops_left-1) not in visited:
                    heapq.heappush(minHeap, (cost_so_far+extra, nb, stops_left-1))
        
        return -1