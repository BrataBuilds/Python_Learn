"""You are given two non-empty linked lists representing two non-negative integers. 
The digits are stored in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.
You may assume the two numbers do not contain any leading zero, except the number 0 itself."""
# Definition for singly-linked list.
from typing import List, Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        i = 0
        num1 = 0
        num2 = 0
        while (l1!=None):
            num1+=10**i * l1.val
            l1=l1.next
            i+=1
        i=0
        while (l2!=None):
            num2+=10**i * l2.val
            l2=l2.next
            i+=1
        s = num1 + num2
        head = ListNode()
        temp = head
        while (s>0):
            temp.val = s % 10
            if s<10:
                temp.next=None
                break
            new = ListNode()
            temp.next = new
            temp = new
            s//=10
        return head
print(Solution().addTwoNumbers([2,4,3],[5,6,4]))