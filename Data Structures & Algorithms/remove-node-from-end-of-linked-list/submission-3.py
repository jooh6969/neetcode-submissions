# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        tmp = head
        while tmp:
            count += 1
            tmp = tmp.next
        val = count - n
        if val == 0:
            return head.next
        ptr = head
        for i in range(val - 1):
            ptr = ptr.next
        ptr.next = ptr.next.next
        return head


        