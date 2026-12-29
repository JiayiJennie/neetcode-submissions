"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        itvMap = {} # startTime: interval
        for i in intervals:
            if i.start in itvMap:
                return False
            itvMap[i.start] = i
    
        last_end = 0
        for s in sorted(itvMap.keys()):
            if s < last_end:
                return False
            last_end = itvMap[s].end
        
        return True


