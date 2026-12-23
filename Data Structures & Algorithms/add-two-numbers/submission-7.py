# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        shift = dummy
        carry = 0
        sumVal = 0
        while l1 or l2 or carry:
            # get all values
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            # add values and create a node of the sum
            sumVal = val1 + val2 + carry
            carry = sumVal // 10
            val = ListNode(sumVal%10)

            # update all pointers
            shift.next = val
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            shift = shift.next
        return dummy.next
            
        