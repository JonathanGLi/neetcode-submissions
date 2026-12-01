class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        sorted_intervals = sorted(intervals)

        sorted_intervals.append([float('inf'), float('inf')])

        res = []

        cur_start_time = sorted_intervals[0][0]
        cur_end_time = sorted_intervals[0][1]


        for start_time, end_time in sorted_intervals:
            if start_time <= cur_end_time:
                cur_end_time = max(end_time, cur_end_time)
            else:
                res.append([cur_start_time, cur_end_time])
                cur_start_time = start_time
                cur_end_time = end_time


        return res


            

