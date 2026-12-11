# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        #break into 2 linked list
        second = slow.next
        slow.next = None
        prev = None
        #reverse second linked list
        while second!=None:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp
        #merge 2 linked lists
        h1, h2 = head, prev
        while h2:
            tmp1, tmp2 = h1.next, h2.next
            h1.next = h2
            h2.next = tmp1
            h1, h2 = tmp1, tmp2
            


        