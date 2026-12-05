# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        """
        O(n) time
        O(1) space
        """
        res = ListNode()
        res_cur = res

        while head is not None:
            if head.next is None or head.val != head.next.val:
                tmp = head.next
                head.next = None

                res_cur.next = head
                res_cur = res_cur.next

                head = tmp
                continue

            v = head.val # duplicate val to remove
            while head is not None and head.val == v:
                head = head.next

        return res.next
