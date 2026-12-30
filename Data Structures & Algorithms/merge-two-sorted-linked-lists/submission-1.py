# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        ptr1 = list1
        ptr2 = list2
        dummy = ListNode()
        tail = dummy
        while ptr1 and ptr2:
            if ptr1.val > ptr2.val:
                tmp2 = ptr2.next
                tail.next = ptr2
                tail = tail.next
                ptr2 = tmp2
            elif ptr1.val == ptr2.val:
                tmp1 = ptr1.next
                tmp2 = ptr2.next
                tail.next = ptr1
                tail = tail.next
                tail.next = ptr2
                tail = tail.next
                ptr1 = tmp1
                ptr2 = tmp2
            else:
                tmp1 = ptr1.next
                tail.next = ptr1
                tail = tail.next
                ptr1 = tmp1
        if ptr1:
            tail.next = ptr1

        if ptr2:
            tail.next = ptr2
        return dummy.next