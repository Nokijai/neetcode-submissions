class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        left = 1 
        right = max(piles)
        best = float('inf')
        while left <= right:
            mid = left + (right - left) // 2
            required_time = [(pile + mid - 1) // mid for pile in piles]

            total = sum(required_time)
            
            if total > h:
                left = mid + 1
                continue
            elif total <= h:
                best = min(mid , best)
                right = mid - 1
                continue
        return best