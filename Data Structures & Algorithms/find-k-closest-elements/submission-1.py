class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        left = 0

        while left < len(arr) - k:
            if x - arr[left] <= arr[left+k] - x:
                break
            left += 1
        
        return arr[left:left+k]