# https://leetcode.com/problems/meeting-rooms/description/
# https://neetcode.io/problems/meeting-schedule/question?list=neetcode150

# approach
# can sort the intervals based on start time
# if there's any overlap, which we can find by comparing end time with start of next interval, return False

# time O(nlogn) sorting | space O(n) storing sorted array
# Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals = sorted(intervals, key=lambda i: i.start)
        for i in range(1, len(intervals)):
            if intervals[i].start < intervals[i-1].end: return False
        return True
