class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        group = set()
        count =  0
        row , col = len(grid) , len(grid[0])
        
        def island(i , j):
            if i < 0  or j < 0 or i >= row or j >= col:
                return
            if grid[i][j] == "0" or (i , j) in group:
                return
            
            group.add((i , j))

            island(i + 1 , j)
            island(i - 1 , j)
            island(i , j + 1)
            island(i , j - 1)

        for x in range(row):
            for y in range(col):
                if grid[x][y] == "1" and (x , y) not in group:
                    island(x , y)
                    count += 1

        return count 
