from lc import *

# https://leetcode.com/problems/traffic-signal-color/solutions/7878172/easy-python-solution-one-liner-by-arpit_-np6t/?envType=daily-question&envId=2026-12-27

class Solution:
    def trafficSignal(self,t:int)->str:
        return'Green Orange Invalid Red'.split()[[0,30].index(t) if t in(0,30) else 2+(30<t<91)]

class Solution:
    def trafficSignal(self,t:int)->str:
        return'Green Orange Invalid Red'.split()[{0:0,30:1}.get(t,2+(30<t<91))]

class Solution:
    def trafficSignal(self,t:int)->str:
        return{0:'Green',30:'Orange'}.get(t,['Invalid','Red'][30<t<91])

test('''
3894. Traffic Signal Color
Easy
Topics
premium lock icon
Companies
Hint
You are given an integer timer representing the remaining time (in seconds) on a traffic signal.

The signal follows these rules:

If timer == 0, the signal is "Green"
If timer == 30, the signal is "Orange"
If 30 < timer <= 90, the signal is "Red"
Return the current state of the signal. If none of the above conditions are met, return "Invalid".

 

Example 1:

Input: timer = 60

Output: "Red"

Explanation:

Since timer = 60, and 30 < timer <= 90, the answer is "Red".

Example 2:

Input: timer = 5

Output: "Invalid"

Explanation:

Since timer = 5, it does not satisfy any of the given conditions, the answer is "Invalid".

 

Constraints:

0 <= timer <= 1000
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
58,814/70.8K
Acceptance Rate
83.1%
Topics
Mid Level
Math
String
Simulation
Biweekly Contest 180
icon
Companies
Hint 1
Simulate as described
''')
