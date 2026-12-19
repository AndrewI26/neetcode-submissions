from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indeg = [0 for _ in range(numCourses)]
        leads_to = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            indeg[a] += 1
            leads_to[b].append(a)

        order = []
        q = deque([c for c, indegree in enumerate(indeg) if indegree == 0])
        while q:
            c = q.pop()
            order.append(c)

            next_courses = leads_to[c]
            for next_course in next_courses:
                indeg[next_course] -= 1
                if indeg[next_course] == 0:
                    q.append(next_course)
            
        return order if len(order) == numCourses else []

