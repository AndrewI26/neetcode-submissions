from collections import deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        leads_to = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            leads_to[a].append(b)
        
        answer = []
        for src, dest in queries:
            q = deque([src])
            visited = set([src])

            valid_search = False
            while q:
                c = q.popleft()
                if c == dest:
                    valid_search = True
                    break

                next_courses = leads_to[c]

                for next_c in next_courses:
                    if next_c in visited: continue
                    q.append(next_c)
                    visited.add(next_c)
            
            answer.append(valid_search)
        
        return answer



        