class Solution:
    def removeInterval(self, intervals: List[List[int]], toBeRemoved: List[int]) -> List[List[int]]:

        if not toBeRemoved:
            return intervals
        
        lower, upper = toBeRemoved
        new_start = new_end = 0

        output : list[list[int]] = []

        for start, end in intervals:
            if start > upper or end < lower:
                output.append([start, end])
            else:
                if start < lower:
                    output.append([start, lower])
                if end > upper:
                    output.append([upper, end])
        
        return output
            
            
