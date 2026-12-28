"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        sorted(intervals, key=lambda i: i.start)

        for i in range(len(intervals) - 1):
            cur_end = intervals[i].end
            next_start = intervals[i + 1].start
            if next_start < cur_end:
                return False

        return True