from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        fast = head
        slow = head

        def advance(node: Optional[ListNode]) -> Optional[ListNode]:
            if node is None:
                return node
            node = node.next
            return node

        while fast is not None and fast.next is not None:
            slow = advance(slow)
            fast = advance(fast)
            fast = advance(fast)
        return slow
