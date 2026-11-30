from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, g):
        n=len(g)
        if g[0][0] or g[-1][-1]: return -1
        q=deque([(0,0,1)])
        while q:
            r,c,d=q.popleft()
            if (r,c)==(n-1,n-1): return d
            for i in range(-1,2):
                for j in range(-1,2):
                    x,y=r+i,c+j
                    if 0<=x<n and 0<=y<n and g[x][y]==0:
                        g[x][y]=1
                        q.append((x,y,d+1))
        return -1