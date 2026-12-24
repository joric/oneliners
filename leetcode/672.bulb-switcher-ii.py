from lc import *

# https://leetcode.com/problems/bulb-switcher-ii/solutions/107288/python-o1-with-detailed-analysis-by-liqi-avku/?envType=daily-question&envId=2026-12-25

class Solution(object):
    def flipLights(self, n, m):
        if m == 0: 
            return 1
        elif n == 1:
            return 2
        elif n == 2:
            return 3 if m<2 else 4
        else:
            if m == 1:
                return 4
            elif m == 2:
                return 7
            else:
                return 8

# https://leetcode.com/problems/bulb-switcher-ii/solutions/223202/pointless-one-line-solution-by-wen_jia-li1e/?envType=daily-question&envId=2026-12-25

# return "1111122213441478"[(min(n, 3) * 4) + min(m, 3)] - '0';

# https://leetcode.com/problems/bulb-switcher-ii/solutions/3095593/python-one-line-o1-by-mfatihuslu-c2q1/?envType=daily-question&envId=2026-12-25

class Solution:
    def flipLights(self,n,p):
        return [[1,1,1],[2,3,4],[2,4,7],[2,4,8]][min(p,3)][min(n-1,2)]

# https://leetcode.com/problems/bulb-switcher-ii/solutions/107274/2-line-python-recursive-with-explanation-p0rl/?envType=daily-question&envId=2026-12-25

class Solution(object):
    def flipLights(self, n, m):
        m, n = min(3, m), min(3, n)
        return 1 if n == 0 or m == 0 else self.flipLights(n - 1,  m) + self.flipLights( n - 1, m - 1)      

# https://leetcode.com/problems/bulb-switcher-ii/solutions/491184/python3-find-regular-parttern-by-zhangju-5f6u/?envType=daily-question&envId=2026-12-25

class Solution:
    def flipLights(self, n: int, m: int) -> int:
        return min(1<<(n:=min(n,3)),1+m*n)

class Solution:
    def flipLights(self,n,m):
        return min(8,2**n,m*n+1,m*3+1)

test('''
672. Bulb Switcher II
Medium
Topics
premium lock icon
Companies
There is a room with n bulbs labeled from 1 to n that all are turned on initially, and four buttons on the wall. Each of the four buttons has a different functionality where:

Button 1: Flips the status of all the bulbs.
Button 2: Flips the status of all the bulbs with even labels (i.e., 2, 4, ...).
Button 3: Flips the status of all the bulbs with odd labels (i.e., 1, 3, ...).
Button 4: Flips the status of all the bulbs with a label j = 3k + 1 where k = 0, 1, 2, ... (i.e., 1, 4, 7, 10, ...).
You must make exactly presses button presses in total. For each press, you may pick any of the four buttons to press.

Given the two integers n and presses, return the number of different possible statuses after performing all presses button presses.

 

Example 1:

Input: n = 1, presses = 1
Output: 2
Explanation: Status can be:
- [off] by pressing button 1
- [on] by pressing button 2
Example 2:

Input: n = 2, presses = 1
Output: 3
Explanation: Status can be:
- [off, off] by pressing button 1
- [on, off] by pressing button 2
- [off, on] by pressing button 3
Example 3:

Input: n = 3, presses = 1
Output: 4
Explanation: Status can be:
- [off, off, off] by pressing button 1
- [on, off, on] by pressing button 2
- [off, on, off] by pressing button 3
- [off, on, on] by pressing button 4
 

Constraints:

1 <= n <= 1000
0 <= presses <= 1000
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
34,721/67.2K
Acceptance Rate
51.7%
Topics
Principal
Math
Bit Manipulation
Depth-First Search
Breadth-First Search
icon
Companies
Similar Questions
Bulb Switcher
Medium
Number of Times Binary String Is Prefix-Aligned
Medium
''')
