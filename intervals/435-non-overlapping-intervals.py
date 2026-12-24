class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        """
        Greedy Interval Scheduling Algorithm
        Find max number of non-overlapping intervals, then
        find number of intervals to remove

        Time: O(n log n)
        Space: O(1)
        """
        n = len(intervals)
        chosen = 0 # max number of non-overlapping intervals

        # order by earliest finish time
        intervals.sort(key=lambda i: i[1])

        cur_end = intervals[0][1]
        chosen = 1

        for i in range(1, n):
            s, f = intervals[i]

            if s >= cur_end:
                chosen += 1
                cur_end = f

        return n - chosen
        