# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None

        prev = None
        curr = second
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        second = prev
        first = head
        while second:
            tmp1 = first.next      # save the old next of the front row
            tmp2 = second.next     # save the old next of the back row
            first.next = second    # front node points to a back node
            second.next = tmp1     # back node points to the old front next
            first = tmp1           # move on
            second = tmp2


