class TimeMap:

    def __init__(self):
        self.values = defaultdict(list) # key -> (val, t)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.values[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        vals = self.values.get(key)
        if not vals or vals[0][1] > timestamp:
            return ''
        
        l, r = 0, len(vals) - 1
        while l < r:
            mid = (l + r + 1) // 2
            if vals[mid][1] <= timestamp:
                l = mid
            else: 
                r = mid - 1
        return vals[l][0]
