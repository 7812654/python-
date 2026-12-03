class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def ReverseList(self , head: ListNode) -> ListNode:
        if not head:
            return None

        pre = None
        while head != None:
            new_node = head.next
            head.next = pre
            pre = head
            head = new_node
        return pre