import heapq
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        el_heap = [(l.val, l_i, l) for l_i, l in enumerate(lists) if l]
        heapq.heapify(el_heap)

        if not el_heap:
            return None
        
        _, l_i, result = heapq.heappop(el_heap)
        if result.next:
            heapq.heappush(el_heap, (result.next.val, l_i, result.next))

        head = result

        while el_heap:
            _, l_i, node = heapq.heappop(el_heap)
            if node.next:
                heapq.heappush(el_heap, (node.next.val, l_i, node.next))

            result.next = node
            result = node
        
        return head
