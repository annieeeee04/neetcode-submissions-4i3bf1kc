class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        jobs = sorted((enq, prod, idx) for idx, (enq, prod) in enumerate(tasks))
        minHeap, res = [], []
        n = len(jobs)
        time, i = 0, 0

        while len(res) < n:
            if not minHeap and time < jobs[i][0]:
                time = jobs[i][0]
            
            while i < n and jobs[i][0] <= time:
                heapq.heappush(minHeap, (jobs[i][1], jobs[i][2]))
                i += 1
            
            proc, idx = heapq.heappop(minHeap)
            time += proc
            res.append(idx)
        
        return res