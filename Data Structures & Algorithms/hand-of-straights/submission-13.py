class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        graph = defaultdict(int)
        for key in hand:
            graph[key] = graph.get(key, 0) + 1
        minHeap = list(graph.keys())
        heapq.heapify(minHeap)
        
        while minHeap:
            i = minHeap[0]
            for j in range(i, i + groupSize):
                if j not in graph:
                    return False
                graph[j] -= 1
                if graph[j] == 0:
                    if j != minHeap[0]:
                        return False
                    heapq.heappop(minHeap)
        return True