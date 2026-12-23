import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) >= 2:
            y = heapq.heappop_max(stones)
            x = heapq.heappop_max(stones)

            if x < y:
                heapq.heappush_max(stones, y - x)
        
        return stones[0] if stones else []
        