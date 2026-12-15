class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS= len(grid)
        COLS = len(grid[0])
        count = 0
        

        def dfs(row, col):
            # base case
            if row>=0 and col>=0 and row<ROWS and col<COLS and grid[row][col]!='0':
                grid[row][col]='0'
                dfs(row+1,col)
                dfs(row,col+1)
                dfs(row-1,col)
                dfs(row,col-1)


        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col]=='1':
                    count+= 1
                    dfs(row,col)

        


        return count




'''
1 - land
0 - water

'''