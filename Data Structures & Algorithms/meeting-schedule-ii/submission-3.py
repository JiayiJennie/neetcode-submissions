"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        stamps = []
        for itv in intervals:
            stamps.append((itv.start, 0))
            stamps.append((itv.end-0.1, 1))
        
        sorted_stamps = sorted(stamps, key = lambda x:x[0])

        max_num = 0
        num_rooms = 0
        for s in sorted_stamps:
            if s[1] == 0:
                num_rooms += 1
                max_num = max(max_num, num_rooms)
            else:
                num_rooms -= 1

        return max_num


        