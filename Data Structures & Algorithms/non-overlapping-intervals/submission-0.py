class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda i: i[1])

        lastEnd = -50000
        count = 0
        for start, end in intervals:
            if start >= lastEnd:
                count += 1
                lastEnd = end 
        
        return len(intervals) - count
        

            

