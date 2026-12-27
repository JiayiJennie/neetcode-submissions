class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-a for a in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            x = heapq.heappop(heap)
            y = heapq.heappop(heap)
            if x != y:
                heapq.heappush(heap, -abs(y-x))
        return -heap[0] if heap else 0


        