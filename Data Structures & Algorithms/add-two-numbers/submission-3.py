# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #stored in reverse order
        #single digit in each node
        #creating a new LL 
        #are both LL the same size? No

        summedList = ListNode(0)
        summedHead = summedList
        carry = 0

        while l1 or l2:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry
            summedHead.val = total % 10
            carry = total // 10

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

            if l1 or l2:
                summedHead.next = ListNode(0)
                summedHead = summedHead.next

        if carry > 0:
            summedHead.next = ListNode(carry)
        
        return summedList

