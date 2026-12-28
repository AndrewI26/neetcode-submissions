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
        intervals.sort(key=lambda i: i.end)

        ongoing = deque()
        rooms = 0

        for interval in intervals:
            while ongoing and ongoing[0].end <= interval.start:
                ongoing.popleft()

            ongoing.append(interval)
            rooms = max(rooms, len(ongoing))
        
        return rooms

