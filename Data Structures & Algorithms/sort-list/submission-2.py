# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #first we need to find the base case

        if not head or not head.next:
            return head

        #split the head into 2 
        left = head
        right = self.findMid(head)
        tmp = right.next
        right.next = None
        right = tmp

        right = self.sortList(right)
        left = self.sortList(left)

        return self.merge(left, right)



    def findMid(self, head):
        #use the fast and slow pointer method
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow

    def merge(self, list1, list2):

        tmp = dummyNode = ListNode()

        while list1 and list2:
            if list1.val < list2.val:
                tmp.next = list1
                list1 = list1.next
            else:
                tmp.next = list2
                list2 = list2.next
            tmp = tmp.next

        if list1:
            tmp.next = list1
        if list2:
            tmp.next = list2

        return dummyNode.next