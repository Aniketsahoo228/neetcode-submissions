class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        count = 0

        def island(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1":
                return                      # off the grid, or water, or already visited

            grid[r][c] = "0"                # mark visited (sink the land)

            island(r + 1, c)                # down
            island(r - 1, c)                # up
            island(r, c + 1)                # right
            island(r, c - 1)                # left

        for x in range(rows):
            for y in range(cols):
                if grid[x][y] == "1":       # new, unvisited land
                    island(x, y)            # sink the whole island
                    count += 1              # count it once

        return count