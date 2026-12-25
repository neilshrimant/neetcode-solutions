"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        intervals.sort(key=lambda x : x.start)
        max_end = max(i.end for i in intervals)
        mp = [0] * (max_end + 1)
        for i in intervals:
            mp[i.start] += 1
            mp[i.end] -= 1
        active = 0
        max_active = 0
        for i in range(len(mp)):
            delta = mp[i]
            active += delta
            max_active = max(active, max_active)
        return max_active