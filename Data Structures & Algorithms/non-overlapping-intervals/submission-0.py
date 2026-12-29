class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        sorted_intervals = sorted(intervals, key = lambda x:x[1])

        prev_end = sorted_intervals[0][1]
        remove = 0
        for itv in sorted_intervals[1:]:
            if itv[0] < prev_end:
                remove += 1
            else:
                prev_end = itv[1]
        
        return remove
                
