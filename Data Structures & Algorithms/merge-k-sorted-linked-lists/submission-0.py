# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None 
        if len(lists)==1:
            return lists[0]
        def mergetwo(head1,head2):
            temp1,temp2=head1,head2
            head=ListNode(-100000)
            temp=head
            while temp1 and temp2:
                if temp1.val < temp2.val:
                    temp11=temp1.next
                    temp.next=temp1
                    temp=temp.next
                    temp1=temp11
                else:
                    temp22=temp2.next
                    temp.next=temp2
                    temp=temp.next
                    temp2=temp22
            if temp1:
                temp.next=temp1
            elif temp2:
                temp.next=temp2
            return head.next
        n=len(lists)
        i=1
        while i < n:
            lists[i]=mergetwo(lists[i-1],lists[i])
            i+=1
        return lists[-1]
