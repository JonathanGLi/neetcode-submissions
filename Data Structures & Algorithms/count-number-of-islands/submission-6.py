class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        # Loop through each index. If it's a 1, run DFS to make it a 2. 

        # The time complexity of DFS is O(E), which is bounded by V^2. Because we could look at each edge once and only once. 

        ROWS = len(grid)
        COLS = len(grid[0])

        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]


        def dfs(i, j) -> None:

            if i < 0 or i >= ROWS or j <0 or j>=COLS:
                return 

            if grid[i][j] != "1":
                return 

            grid[i][j] = "2"

            for a, b in dirs:
                new_i, new_j = i+a, j+b
                dfs(new_i, new_j)

        
        islands = 0

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1":
                    dfs(i, j)
                    islands += 1

        return islands




                






