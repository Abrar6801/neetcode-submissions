class Solution:
    def maxAreaOfIsland(self, grid):
        max_area = 0
        rows = len(grid)
        cols = len(grid[0])

        def dfs(row,col):
            if row < 0 or row >= rows or col < 0 or col >= cols or grid[row][col]==0:
                return 0
            grid[row][col] = 0
            current_area = 1
            current_area += dfs(row+1,col)
            current_area += dfs(row-1,col)
            current_area += dfs(row,col+1)
            current_area += dfs(row,col-1)

            return current_area
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    max_area = max(max_area, dfs(i,j))
        return max_area