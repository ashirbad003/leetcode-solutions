class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            # L[i][j]: consecutive 1s ending at (i, j) going left
            # R[i][j]: consecutive 1s starting at (i, j) going right
            L = [[0] * n for _ in range(m)]
            R = [[0] * n for _ in range(m)]
            for i in range(m):
                for j in range(n):
                    if g[i][j]:
                        L[i][j] = (L[i][j - 1] if j > 0 else 0) + 1
            for i in range(m):
                for j in range(n - 1, -1, -1):
                    if g[i][j]:
                        R[i][j] = (R[i][j + 1] if j < n - 1 else 0) + 1

            total = 0
            prev = [0] * n  # pyramid heights of the row below
            for i in range(m - 1, -1, -1):
                cur = [0] * n
                for j in range(n):
                    if g[i][j]:
                        cur[j] = min(L[i][j], R[i][j], prev[j] + 1)
                        total += cur[j] - 1  # heights 2..cur[j]
                prev = cur
            return total

        # Pyramids + inverse pyramids (inverse = pyramids on the flipped grid)
        return count(grid) + count(grid[::-1])