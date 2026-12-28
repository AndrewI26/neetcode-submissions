class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i: i[0])
        if not intervals:
            return []

        result = [intervals[0]]

        for start, end in intervals:
            prev_s = result[-1][0]
            prev_e = result[-1][1]

            if start <= prev_e:
                result[-1][1] = max(prev_e, end)
            else:
                result.append([start, end])
        
        return result


