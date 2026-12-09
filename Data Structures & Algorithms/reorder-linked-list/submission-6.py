class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast = head.next
        slow = head

        # Find middle
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next


        # move it one node up to get to get it where we want
        node = slow.next

        # previous node will be None
        prev = None
        slow.next = None # check removing this line

        while node:
            nextNode = node.next
            node.next = prev
            prev = node
            node = nextNode

        head2 = prev

        # Merge
        while head2:
            next1 = head.next
            next2 = head2.next

            head.next = head2
            head2.next = next1

            head = next1
            head2 = next2