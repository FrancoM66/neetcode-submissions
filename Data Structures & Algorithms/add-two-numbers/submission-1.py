# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        sumedList = ListNode(0)

        l1head = l1
        l2head = l2
        sumedhead = sumedList
        carry= 0

        while l1head or l2head:
            val1 = l1head.val if l1head else 0
            val2 = l2head.val if l2head else 0
            total = carry + val1 + val2
            sumedhead.val = total % 10
            carry = total // 10
            l1head = l1head.next if l1head else None
            l2head = l2head.next if l2head else None
            if l2head or l1head:
                sumedhead.next = ListNode(0)
                sumedhead = sumedhead.next
        
        if carry > 0:
            sumedhead.next = ListNode(carry)

        return sumedList


        