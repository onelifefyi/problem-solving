# https://leetcode.com/problems/linked-list-cycle/

# approach:
# simplest is to have a set, and keep inserting till something repeats or we reach the end
# time O(n) | space O(n)

# better:
# to not use any space, can use two pointer approach, slow and fast
# fast jumps by two and slow by one, if there's a cycle, they'll intersect
# time O(n) | space O(1)
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

    # def hasCycle(self, head):
    #     if not head or not head.next: return False
    #     slow, fast = head, head
    #     while fast.next and fast.next.next:
    #         slow = slow.next
    #         fast = fast.next.next
    #         if slow == fast: return True
    #     return False

    # better implementation, same algo
    def hasCycle(self, head):
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast: return True
        return False
