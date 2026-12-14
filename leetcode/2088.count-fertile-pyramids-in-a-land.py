from lc import *

# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/solutions/2116180/python-8-lines-count-the-number-of-squar-y3e0/?envType=daily-question&envId=2026-12-14

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        def helper(grid):
            dp = [[-1] * (n + 2) for _ in range(m + 1)] 
            for i in range(m - 1, -1, -1):
                for j in range(1, n + 1):
                    if grid[i][j - 1]:
                        dp[i][j] = min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1]) + 1
            return sum(max(0, col) for row in dp for col in row)
        return helper(grid) + helper([row[::-1] for row in grid[::-1]]) 

class Solution:
    def countPyramids(self, g: List[List[int]]) -> int:
        m, n = len(g), len(g[0])
        def f(g):
            p = [[-1] * (n + 2) for _ in range(m + 1)] 
            for i in range(m - 1, -1, -1):
                for j in range(1, n + 1):
                    if g[i][j - 1]:
                        p[i][j] = min(p[i + 1][j - 1], p[i + 1][j], p[i + 1][j + 1]) + 1
            return sum(max(0, c) for r in p for c in r)
        return f(g)+f([r[::-1]for r in g[::-1]]) 

class Solution:
    def countPyramids(self, g: List[List[int]]) -> int:
        return(f:=lambda a:a and(b:=x&(a&a//2&a//4)>>n).bit_count()+f(b))(x:=int((s:=''.join(str(r)[1::3]+'0'for r in g))+'0'*(n:=len(g[0]))+s[::-1],2))

test('''
2088. Count Fertile Pyramids in a Land
Hard
Topics
premium lock icon
Companies
Hint
A farmer has a rectangular grid of land with m rows and n columns that can be divided into unit cells. Each cell is either fertile (represented by a 1) or barren (represented by a 0). All cells outside the grid are considered barren.

A pyramidal plot of land can be defined as a set of cells with the following criteria:

The number of cells in the set has to be greater than 1 and all cells must be fertile.
The apex of a pyramid is the topmost cell of the pyramid. The height of a pyramid is the number of rows it covers. Let (r, c) be the apex of the pyramid, and its height be h. Then, the plot comprises of cells (i, j) where r <= i <= r + h - 1 and c - (i - r) <= j <= c + (i - r).
An inverse pyramidal plot of land can be defined as a set of cells with similar criteria:

The number of cells in the set has to be greater than 1 and all cells must be fertile.
The apex of an inverse pyramid is the bottommost cell of the inverse pyramid. The height of an inverse pyramid is the number of rows it covers. Let (r, c) be the apex of the pyramid, and its height be h. Then, the plot comprises of cells (i, j) where r - h + 1 <= i <= r and c - (r - i) <= j <= c + (r - i).
Some examples of valid and invalid pyramidal (and inverse pyramidal) plots are shown below. Black cells indicate fertile cells.


Given a 0-indexed m x n binary matrix grid representing the farmland, return the total number of pyramidal and inverse pyramidal plots that can be found in grid.

 

Example 1:


Input: grid = [[0,1,1,0],[1,1,1,1]]
Output: 2
Explanation: The 2 possible pyramidal plots are shown in blue and red respectively.
There are no inverse pyramidal plots in this grid. 
Hence total number of pyramidal and inverse pyramidal plots is 2 + 0 = 2.
Example 2:


Input: grid = [[1,1,1],[1,1,1]]
Output: 2
Explanation: The pyramidal plot is shown in blue, and the inverse pyramidal plot is shown in red. 
Hence the total number of plots is 1 + 1 = 2.
Example 3:


Input: grid = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
Output: 13
Explanation: There are 7 pyramidal plots, 3 of which are shown in the 2nd and 3rd figures.
There are 6 inverse pyramidal plots, 2 of which are shown in the last figure.
The total number of plots is 7 + 6 = 13.
 

Constraints:

m == grid.length
n == grid[i].length
1 <= m, n <= 1000
1 <= m * n <= 105
grid[i][j] is either 0 or 1.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
21,707/29.6K
Acceptance Rate
73.4%
Topics
Senior Staff
Array
Dynamic Programming
Matrix
Biweekly Contest 66
icon
Companies
Hint 1
Think about how dynamic programming can help solve the problem.
Hint 2
For any fixed cell (r, c), can you calculate the maximum height of the pyramid for which it is the apex? Let us denote this value as dp[r][c].
Hint 3
How will the values at dp[r+1][c-1] and dp[r+1][c+1] help in determining the value at dp[r][c]?
Hint 4
For the cell (r, c), is there a relation between the number of pyramids for which it serves as the apex and dp[r][c]? How does it help in calculating the answer?
Similar Questions
Count Square Submatrices with All Ones
Medium
Get Biggest Three Rhombus Sums in a Grid
Medium
''')
