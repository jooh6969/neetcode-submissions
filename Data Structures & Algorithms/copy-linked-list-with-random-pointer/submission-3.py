"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return head
        dummy = Node(0)
        tail = dummy
        curr = head
        # need a mapping for A -> A', so I can link back for random
        mappings = {}
        while curr:
            tail.next = Node(curr.val)
            mappings[curr] = tail.next
            curr = curr.next
            tail = tail.next
        tmp = head
        tail = dummy.next
        while tmp:
            tail.random = mappings.get(tmp.random)
            tail = tail.next
            tmp = tmp.next
        return dummy.next
        
        