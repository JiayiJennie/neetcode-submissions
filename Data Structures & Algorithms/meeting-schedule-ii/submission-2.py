"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        s = 1000000   # start of all meetings
        e = 0         # end of all meetings
        for itv in intervals:
            s = min(s, itv.start)
            e = max(e, itv.end)
        
        if e-s <= 0:
            return 0

        bucket = [0]*(e-s) # (s,s+1), (s+1,s+2), ..., (e-1,e)
        for itv in intervals:
            for time in range(itv.start, itv.end):
                bucket[time-s] += 1

        return max(bucket)




