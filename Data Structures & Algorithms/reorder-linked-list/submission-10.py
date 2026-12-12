# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head
        #move fast and clow pointers to locate start of linked list2
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        l2 = slow.next
        slow.next = None
        
        #reverse second linked list
        curr = l2
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        #now the head of rversed linked list is prev
        #move through l1 and prev and join both the linked lists
        #we know that length of reversed linked list is less than l1
        l1 = head
        while prev:
            tmp1, tmp2 = l1.next, prev.next
            l1.next = prev
            prev.next = tmp1
            l1, prev = tmp1, tmp2



        