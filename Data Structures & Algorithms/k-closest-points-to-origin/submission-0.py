class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for p in points:
            x,y = p[0], p[1]
            d = math.sqrt(x**2 + y**2)
            distances.append((d,x,y))
        heapq.heapify(distances)
        res = []
        for _ in range(k):
            pop = heapq.heappop(distances)
            x,y = pop[1],pop[2]
            res.append([x,y])
        return res

        