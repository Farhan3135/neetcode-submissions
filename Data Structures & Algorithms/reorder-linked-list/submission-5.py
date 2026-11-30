# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        # find mid node
        fast = head
        main = head
        slow = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next
            fast = fast.next
        
        second = slow.next
        slow.next = None


        # reverse the second half of the list
        prev = None
        while second:
            nextNode = second.next
            second.next = prev
            prev = second
            second = nextNode
        

        # left to right right to left
        while prev:
            nextLeft = head.next
            head.next = prev
            head = nextLeft
            # break if left is right
            
            nextRight = prev.next
            prev.next = head
            prev = nextRight
        
