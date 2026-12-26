class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        group = set()                      # remembers visited land cells
        count = 0
        rows, cols = len(grid), len(grid[0])

        def island(i, j):
            if i < 0 or j < 0 or i >= rows or j >= cols:
                return                     # off the grid
            if grid[i][j] == "0" or (i, j) in group:
                return                     # water, or already visited

            group.add((i, j))              # mark this cell as seen

            island(i + 1, j)               # down
            island(i - 1, j)               # up
            island(i, j + 1)               # right
            island(i, j - 1)               # left

        for x in range(rows):
            for y in range(cols):
                if grid[x][y] == "1" and (x, y) not in group:
                    island(x, y)           # explore the whole island
                    count += 1             # count it once

        return count