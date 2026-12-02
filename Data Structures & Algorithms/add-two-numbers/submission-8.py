# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #can the LL be of differing sizes? -yes
        #we can only hold 1-9 in the node what happens if the sum > 9? -carry over

        l3 = ListNode(0)
        l3Head = l3
        carry = 0

        while l1 or l2:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry

            carry = total // 10

            l3Head.val = total % 10

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

            if l1 or l2:
                l3Head.next = ListNode(0)
                l3Head = l3Head.next
        if carry > 0:
            l3Head.next = ListNode(carry)
        return l3
        



