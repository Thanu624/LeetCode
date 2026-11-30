class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        preMap = {i:[] for i in range(numCourses)}
        for curr, pre in prerequisites:
            preMap[curr].append(pre)
        
        visited = set()
        def dfs(curr):
            if curr in visited:
                return False
            if preMap[curr]==[]:
                return True
            
            visited.add(curr)
            for pre in preMap[curr]:
                if not dfs(pre): return False
            visited.remove(curr)
            preMap[curr] = []
            return True

        for curr in range(numCourses):
            if not dfs(curr): return False
        return True
            