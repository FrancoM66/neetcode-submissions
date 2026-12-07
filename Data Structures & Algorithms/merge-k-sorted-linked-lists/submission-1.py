# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # first thing i want to do is get the mergeSort part of the problem out 
        # iterate through K lists combining 2 of the arrays until there is 1
        if len(lists) == 0:
            return

        while len(lists) > 1:
            combinedLists = []

            for i in range(0, len(lists),2):
                left = lists[i]
                right = lists[i+1] if (i + 1) < len(lists) else None

                combinedLists.append(self.mergeSort(left, right))
            lists = combinedLists
        
        return lists[0]

    def mergeSort(self, l1, l2):
        tmp = dummyNode = ListNode()

        while l1 and l2:
            if l1.val <= l2.val:
                tmp.next = l1
                l1 = l1.next
            else:
                tmp.next = l2
                l2 = l2.next
            tmp = tmp.next

        if l1:
            tmp.next = l1
        if l2:
            tmp.next =  l2
        
        return dummyNode.next