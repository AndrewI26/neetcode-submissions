class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        next_to = [[] for _ in range(n)]

        for a, b in edges:
            next_to[a].append(b)
            next_to[b].append(a)
        
        components = 0
        visited = [False for _ in range(n)]

        def mark(node: int):
            if visited[node]:
                return
            
            visited[node] = True
            neighbors = next_to[node]

            for n in neighbors:
                mark(n)


        for node in range(n):
            if not visited[node]:
                components += 1

            mark(node)
        
        return components




