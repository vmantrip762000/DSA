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

        #2 linked lists created
        l2 = slow.next
        l1 = head
        slow.next = None
        #reverse second linked list
        prev = None
        curr = l2
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        #join the 2 linked lists
        l1 = head
        l2 = prev
        while l1 and l2:
            tmp1 = l1.next
            tmp2 = l2.next
            l1.next = l2
            l2.next = tmp1
            l1, l2 = tmp1, tmp2


        