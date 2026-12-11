# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set() #cant do seen = (), this is a tuple so .add wont work. {} also cant work bc its a dict. 

        curr = head

        while curr is not None:
            if curr in seen:
                return True
            seen.add(curr)
            curr = curr.next
        return False
