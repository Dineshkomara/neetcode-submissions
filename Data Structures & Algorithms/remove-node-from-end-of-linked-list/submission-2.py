# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution: 
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head or not head.next:
            return None
        temp=head
        count=0
        while temp:
            count+=1
            temp=temp.next
        if count==n:
            return head.next
        n=count-n
        temp=head
        count=0
        while temp:
            count+=1
            if count == n:
                temp.next=temp.next.next
                break
            temp=temp.next
        return head
