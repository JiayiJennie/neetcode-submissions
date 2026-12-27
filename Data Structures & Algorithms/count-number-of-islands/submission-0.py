class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0

        def dfs(x,y):
            if grid[x][y] == "1":
                grid[x][y] = "0"
                if x+1 < len(grid):
                    dfs(x+1,y)
                if y+1 < len(grid[0]):
                    dfs(x, y+1)
                if x-1 >= 0:
                    dfs(x-1, y)
                if y-1 >= 0:
                    dfs(x, y-1)
                


        for i, row in enumerate(grid):
            for j, val in enumerate(row):
                if val == "1":
                    # print(i,j,val)
                    # print(grid)
                    dfs(i,j)
                    res += 1

        return res




        