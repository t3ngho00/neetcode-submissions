# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if not head:
            return None
        len = 1
        cur = head.next
        while cur:
            len +=1
            cur = cur.next
        if len == 1:
            return None
        if (len-n==0):
            return head.next
        pointer = head
        for i in range(len-1):
            if i == len - n - 1:
                next_node = pointer.next
                if next_node:
                    over_node = next_node.next
                pointer.next = over_node
            pointer = pointer.next
        return head
        