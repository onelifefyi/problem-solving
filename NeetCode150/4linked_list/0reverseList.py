# https://leetcode.com/problems/reverse-linked-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# approach:
# need to use couple of variables
# keep track of next first, then reset curr.next to prev
# repeat till curr becimes null, then return prev
# don't hesitate to use a lot of variables

# time O(n) | space O(1)
def reverseList(head):
    curr = head
    prev = None
    while curr:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    return prev
