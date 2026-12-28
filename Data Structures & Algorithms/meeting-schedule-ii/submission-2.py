from collections import deque
"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda i: i.start)

        ongoing = deque()
        rooms = 0

        for interval in intervals:
            for i in range(len(ongoing) - 1, -1, -1):
                if ongoing[i].end <= interval.start:
                    del ongoing[i]


            ongoing.append(interval)
            rooms = max(rooms, len(ongoing))
        
        return rooms

