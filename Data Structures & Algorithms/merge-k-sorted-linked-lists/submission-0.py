# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # WE are going to iterate through all of the lists and combine them 1 by one until we have no more lists left

        # first check the base case

        if not lists or len(lists) == 0:
            return

        #we need to iterate through each list and combine 2 of the LL together
        while len(lists) > 1:
            combinedList = []
            for i in range(0,len(lists),2):
                l1 = lists[i]
                l2 = lists[i+1] if (i+1) < len(lists) else None

                combinedList.append(self.mergeList(l1,l2))
            lists = combinedList
        return lists[0]



    # to do that we need the foundation of merging a linked lists
    def mergeList(self, l1,l2):

        tmp = dummyNode = ListNode()

        while l1 and l2:
            if l1.val <= l2.val:
                tmp.next = l1
                tmp = tmp.next
                l1 = l1.next
            else:
                tmp.next = l2
                tmp = tmp.next
                l2 = l2.next
        
        # we need to flush the remaining valeus

        if l1:
            tmp.next = l1
        if l2:
            tmp.next = l2

        return dummyNode.next