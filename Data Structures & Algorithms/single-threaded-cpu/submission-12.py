class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        minHeap = []
        jobs = []
        for idx, (enq, proc) in enumerate(tasks):
            jobs.append([enq, proc, idx])
        jobs.sort()
        
        n = len(tasks)
        time = 0
        i = 0
        res = []
        while len(res) < n:
            if not minHeap and time < jobs[i][0]:
                time = jobs[i][0]
            
            while i < n and jobs[i][0] <= time:
                heapq.heappush(minHeap, [jobs[i][1], jobs[i][2]])
                i += 1
            
            proc, idx = heapq.heappop(minHeap)
            time += proc
            res.append(idx)

        return res