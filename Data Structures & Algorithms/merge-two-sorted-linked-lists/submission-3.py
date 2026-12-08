# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        elif not list2:
            return list1
        elif not list1 and not list2:
            return None
        head1 = list1.val
        head2 = list2.val
        # suppose the function returns me the result of the merged tails
        if head1 < head2:
            nxt = list1.next
            list1.next = self.mergeTwoLists(nxt, list2)
            return list1
        else:
            nxt = list2.next
            list2.next = self.mergeTwoLists(list1, nxt)
            return list2