# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #Returning the head of the sorted list
        #We need to create a head and a tail pointer
        #This head is a dummy node that we will throw away
        head = ListNode()
        tail = head

        #We have 2 lists and we want to iterate through them both

        while list1 and list2:
            #we need to check the value of the node

            if list1.val > list2.val:
                tail.next = list2
                list2 = list2.next
            else:
                tail.next = list1
                list1 = list1.next
            #increment tail so that it moves into the new node
            tail = tail.next
        #One list can be greater than the other so we want to make sure that we can append the remaining list to the end
        if list1:
            tail.next = list1
        if list2:
            tail.next = list2

        #We know that the head pointer never moved we only moved the tail

        return head.next