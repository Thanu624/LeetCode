from collections import deque
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        color = {}
        for i in range(len(graph)):
            if i not in color:
                q = deque([i])
                color[i] = 0
                while q:
                    cur = q.popleft()

                    for element in graph[cur]:
                        if element not in color:
                            color[element] = 1 if color[cur] == 0 else 0
                            q.append(element)
                        else:
                            if color[cur] == color[element]:
                                return False
        
        return True

        

