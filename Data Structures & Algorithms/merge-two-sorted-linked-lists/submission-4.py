# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        shift = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                shift.next = list1
                list1 = list1.next
            else:
                shift.next = list2
                list2 = list2.next

            shift = shift.next
        if list1:
            shift.next = list1
        elif list2:
            shift.next = list2
        return dummy.next

        