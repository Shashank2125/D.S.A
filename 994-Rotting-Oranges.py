from collections import deque
class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m,n=len(grid),len(grid[0])
        queue=deque()
        fresh=0
        #counting fresh orange and storing rotten ones
        for r in range(m):
            for c in range(n):
                if grid[r][c]==2:
                    queue.append((r,c))
                elif grid[r][c]==1:
                    fresh+=1
        if fresh==0:
            return 0
        #BFS setup
        minutes=0
        #down,up right,left
        directions=[(1,0),(-1,0),(0,1),(0,-1)]
        while queue and fresh>0:
            for _ in range(len(queue)):
                r,c=queue.popleft()
                #rot the oranges adjacent
                for dr,dc in directions:
                    nr,nc=dr+r,dc+c
                    if(0<=nr<m and 0<=nc<n and grid[nr][nc]==1):
                        grid[nr][nc]=2
                        fresh-=1
                        queue.append((nr,nc))
            minutes+=1
        return minutes if fresh==0 else -1



                

        