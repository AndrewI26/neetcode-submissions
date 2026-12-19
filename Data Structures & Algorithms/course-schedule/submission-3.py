from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indeg = [0 for _ in range(numCourses)]
        leads_to = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            indeg[a] += 1
            leads_to[b].append(a)
        
        q = deque([c for c, num_in in enumerate(indeg) if num_in == 0])
        visited = 0
        while q:
            c = q.popleft()
            visited += 1

            next_to_take = leads_to[c]
            for next_c in next_to_take:
                indeg[next_c] -= 1
                if indeg[next_c] == 0:
                    q.append(next_c)
        
        return visited == numCourses


        