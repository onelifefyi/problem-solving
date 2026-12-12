# https://leetcode.com/problems/merge-two-sorted-lists/

# approach
# start with either, compare the elements, and add the smaller one
# when either ends, insert the remaining

# time O(n or m) whichever is smaller | space O(1)

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def mergeTwoLists(self, list1, list2):
        head = ListNode()
        curr = head
        while list1 and list2:
            if list1.val < list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        if list1: curr.next = list1
        if list2: curr.next = list2
        return head.next
