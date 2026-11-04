# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        

        dummy = ListNode()
        dummy.next = head
        first = dummy
        second = dummy
        while right > 0:
            second = second.next
            right -= 1

        while left-1 > 0:
            first = first.next
            left -=1

        lastPart = second.next
        second.next = None
        prev = None
        curr = first.next
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        first.next = prev

        while prev.next:
            prev = prev.next

        prev.next = lastPart

        return dummy.next


