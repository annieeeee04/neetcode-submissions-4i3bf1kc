class TimeMap:

    def __init__(self):
        self.cache = defaultdict(list) # key -> (val, time)
    
    def set(self, key: str, value: str, timestamp: int) -> None:
        self.cache[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.cache:
            return ''
        vals = self.cache[key]
        l, r = 0, len(vals)-1

        while l <= r:
            mid = (l + r) // 2
            if vals[mid][1] <= timestamp:
                l = mid + 1
            else:
                r = mid - 1
        idx = r
        if r >= 0:
            return vals[r][0]
        return ''
