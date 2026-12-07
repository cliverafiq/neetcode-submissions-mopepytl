from collections import defaultdict, deque

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        
        graph = defaultdict(list)

        for i in range(len(equations)):
            x, y = equations[i]
            v = values[i]
            graph[x].append((y, v))
            graph[y].append((x, 1/v))
        
        def bfs(start, end):
            if start not in graph or end not in graph:
                return -1.0
            q = deque([(start, 1)])
            seen = {start}
            while q:
                node, product = q.popleft()
                if node == end:
                    return product
                for neighbor in graph[node]:
                    if neighbor[0] not in seen:
                        seen.add(neighbor[0])
                        q.append((neighbor[0], product * neighbor[1]))
            return -1.0
                    
        res = []

        for start, end in queries:
            res.append(bfs(start, end))
        return res
