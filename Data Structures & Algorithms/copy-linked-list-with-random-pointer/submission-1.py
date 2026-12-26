"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
            
        copies = []
        node_to_index = {}

        node = head
        i = 0
        while node:
            node_to_index[node] = i
            copies.append(Node(node.val))
            node = node.next
            i += 1

        node = head
        i = 0
        while node:
            if node.random:
                copies[i].random = copies[node_to_index[node.random]]
            if i < len(copies) - 1:
                copies[i].next = copies[i+1]

            node = node.next
            i += 1
        
        return copies[0]