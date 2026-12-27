class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, p in flights:
            graph[u].append((v, p))
        
        visited = set() # (node, stops)
        heap = [(0, k + 1, src)] 

        res = 0
        while heap:
            cost, flights_left, cur = heapq.heappop(heap)
            state = (cur, flights_left)
            if state in visited:
                continue
            if cur == dst:
                return cost

            visited.add(state)
            if flights_left == 0:
                continue
            
            for neighbor, price in graph[cur]:
                next_state = (neighbor, flights_left - 1)
                if next_state not in visited:
                    heapq.heappush(heap, (cost + price, flights_left - 1, neighbor))

        return -1
