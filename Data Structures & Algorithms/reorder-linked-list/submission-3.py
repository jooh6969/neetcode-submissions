# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head.next:
            return None
        count = 0
        tmp = head
        while tmp:
            count += 1
            tmp = tmp.next
        mid = math.ceil(count / 2)
        ptr = head
        for i in range(mid - 1):
            ptr = ptr.next
        ref = ptr.next
        ptr.next = None
        ptr = ref
        prev = None
        # reverse the second half
        while ptr.next:
            nxt = ptr.next
            ptr.next = prev
            prev = ptr
            ptr = nxt
        ptr.next = prev
        while ptr:
            tmp1 = head.next
            tmp2 = ptr.next
            head.next = ptr
            ptr.next = tmp1
            head = tmp1
            ptr = tmp2

        
        