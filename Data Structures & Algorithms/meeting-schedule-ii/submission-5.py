"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        meetings = []
        for itv in intervals:
            meetings.append((itv.start, itv.end))
        sorted_start = sorted(meetings, key=lambda x:x[0])

        heap = [100000] # meeting end time, heap[0] = earlist end time
        heapq.heapify(heap)

        for m in sorted_start:
            if m[0] < heap[0]:
                heapq.heappush(heap, m[1])
            else:
                heapq.heappop(heap)
                heapq.heappush(heap, m[1])
        return len(heap) - 1
    


        