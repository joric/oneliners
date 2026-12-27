from lc import *

# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/solutions/8664454/spread-forward-and-backward-by-stefanpoc-v17x/?envType=daily-question&envId=2026-12-28

class Solution:
    def minLights(self, l: list[int]) -> int:
        a = [v and v+1 for v in l]
        for i in range(1,len(a)):
            a[i] = max(a[i], a[i-1] - 1)
            a[~i] = max(a[~i], a[-i] - 1)
        return-sum(len(g)//-3for k,[*g]in groupby(a,bool)if not k)

class Solution:
    def minLights(self, l: list[int]) -> int:
        p=q=0;a=[p:=max(p-1,v or-1)for v in l];return sum((q:=((p:=max(p-1,v))<0)*-~q)%3==1for v in a[::-1])

class Solution:
    def minLights(self, l: list[int]) -> int:
        p=q=0;a=[p:=max(p-1,v or-1)for v in l];return sum(1&(q:=((p:=max(p-1,v))<0)*-~q%3)for v in a[::-1])

class Solution:
    def minLights(self, l: list[int]) -> int:
        p=q=0;a=[p:=max(p-1,v or-1)for v in l];return sum(1&(q:=((p:=max(p-1,a.pop()))<0)*-~q%3)for v in l)

test('''
3964. Minimum Lights to Illuminate a Road
Medium
Topics
premium lock icon
Companies
Hint
You are given an integer array lights of length n, representing positions 0 through n - 1 on a road.

For each position i:

If lights[i] = v, where v > 0, there is a working bulb at position i that illuminates every position from max(0, i - v) to min(n - 1, i + v), inclusive.
If lights[i] = 0, there is no working bulb at position i.
A position is visible if it is illuminated by at least one working bulb.

You may install additional bulbs at any positions. Each additional bulb installed at position j illuminates positions from max(0, j - 1) to min(n - 1, j + 1), inclusive.

Return the minimum number of additional bulbs required to make every position on the road visible.

 

Example 1:

Input: lights = [0,0,0,0]

Output: 2

Explanation:

One optimal placement is:

Install an additional bulb at position 1, illuminating positions [0, 1, 2].
Install an additional bulb at position 3, illuminating positions [2, 3].
Therefore, the minimum number of additional bulbs required is 2.

Example 2:

Input: lights = [0,0,0,2,0]

Output: 1

Explanation:

Since lights[3] = 2, the working bulb at position 3 illuminates positions [1, 2, 3, 4].
Installing an additional bulb at position 1 illuminates positions [0, 1, 2], making every position visible.
Therefore, the minimum number of additional bulbs required is 1.
 

Constraints:

1 <= n == lights.length <= 105
0 <= lights[i] <= n
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
28,087/74.2K
Acceptance Rate
37.9%
Topics
Staff
Array
Prefix Sum
Biweekly Contest 185
icon
Companies
Hint 1
First mark all positions already visible from the existing working bulbs.
Hint 2
Then scan the road from left to right. Whenever you find the first invisible position i, install a new bulb as far right as possible while still covering i.
Hint 3
Since each additional bulb covers distance 1, the best position is usually i + 1, unless it goes out of bounds. After placing it, skip all positions it covers.
''')
