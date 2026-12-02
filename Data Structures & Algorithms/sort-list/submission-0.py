# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #nlogn means we need to do merge sort
        if not head or not head.next:
            return head
        
        #split the list into 2 halves
        left = head
        #hands back the last node of the front half
        right = self.getMid(head)

        tmp = right.next
        #need to unhook the left half
        right.next = None
        right = tmp

        left = self.sortList(left)
        right = self.sortList(right)

        return self.merge(left, right)
    
    def getMid(self, head):
        #to get the mid point we want to do a slow and fast pointer

        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def merge(self, list1, list2):
        tail = dummy = ListNode()

        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        
        #flush the rest of the nodes
        if list1:
            tail.next = list1
        if list2:
            tail.next = list2

        return dummy.next
