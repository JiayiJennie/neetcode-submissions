class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 0:
            return []

        sorted_intervals = sorted(intervals, key=lambda x:x[0])

        start = -1
        end = -1
        res = []
        for itv in sorted_intervals:
            if end == -1:
                start = itv[0]
                end = itv[1]
            if itv[0] > end and end != -1:   # if it is nonoverlap with previous intervals
                res.append([start,end])
                start = itv[0]               # start of overlapping intervals
                end = itv[1]
            if itv[0] <= end:                      # overlapping with previous one
                end = max(end,itv[1])              # update the end
        res.append([start,end])
        return res

