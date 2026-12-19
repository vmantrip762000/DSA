# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prevGr = dummy
        while True:
            kth = self.getKth(prevGr, k)
            if not kth:
                break
            
            nextGr = kth.next

            #reverse prevGr
            prev, curr = kth.next, prevGr.next
            while curr != nextGr:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            
            #change link to prevGr
            tmp = prevGr.next
            prevGr.next = kth
            prevGr = tmp
        return dummy.next

    def getKth(self, node, k):
        while node and k > 0:
            node = node.next
            k -= 1
        return node
        