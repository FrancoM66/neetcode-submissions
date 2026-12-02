class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m,n = len(grid), len(grid[0])

        #we are going to opt for a dfs strat

        def dfs(i, j):
            #we need to find all of our edge cases 
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != "1":
                return
            else:
                grid[i][j] = "0"
                #run dfs on all cardinal directions

                dfs(i, j+1)
                dfs(i + 1, j)
                dfs(i, j -1)
                dfs(i-1, j)

        num_islands = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    num_islands += 1
                    dfs(i, j)
        
        return num_islands