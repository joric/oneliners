from lc import *

# https://leetcode.com/problems/resulting-string-after-adjacent-removals/solutions/6778927/stack-on-concise-code-by-cjxyuhs4-8ty7/?envType=daily-question&envId=2026-12-05

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for char in s:
            if stack and abs(ord(stack[-1]) - ord(char)) in (1, 25):
                stack.pop()
            else:
                stack.append(char)
        return ''.join(stack)

class Solution:
    def resultingString(self, s: str) -> str:
        q=[];[q and abs(ord(q[-1])-ord(c))in(1,25)and q.pop()or q.append(c)for c in s];return''.join(q)

class Solution:
    def resultingString(self, s: str) -> str:
        r='F';any((r:=[r+c,r[:-1]][(ord(r[-1])-ord(c))**2%78==1])<''for c in s);return r[1:]

class Solution: # MLE
    def resultingString(self, s: str) -> str:
        r='F';[r:=[r+c,r[:-1]][(ord(r[-1])-ord(c))**2%78==1]for c in s];return r[1:]

class Solution:
    def resultingString(self, s: str) -> str:
        return reduce(lambda r,c:[r+c,r[:-1]][(ord(r[-1])-ord(c))**2%78==1],s,'F')[1:]

test('''
3561. Resulting String After Adjacent Removals
Medium
Topics
premium lock icon
Companies
Hint
You are given a string s consisting of lowercase English letters.

You must repeatedly perform the following operation while the string s has at least two consecutive characters:

Remove the leftmost pair of adjacent characters in the string that are consecutive in the alphabet, in either order (e.g., 'a' and 'b', or 'b' and 'a').
Shift the remaining characters to the left to fill the gap.
Return the resulting string after no more operations can be performed.

Note: Consider the alphabet as circular, thus 'a' and 'z' are consecutive.

 

Example 1:

Input: s = "abc"

Output: "c"

Explanation:

Remove "ab" from the string, leaving "c" as the remaining string.
No further operations are possible. Thus, the resulting string after all possible removals is "c".
Example 2:

Input: s = "adcb"

Output: ""

Explanation:

Remove "dc" from the string, leaving "ab" as the remaining string.
Remove "ab" from the string, leaving "" as the remaining string.
No further operations are possible. Thus, the resulting string after all possible removals is "".
Example 3:

Input: s = "zadb"

Output: "db"

Explanation:

Remove "za" from the string, leaving "db" as the remaining string.
No further operations are possible. Thus, the resulting string after all possible removals is "db".
 

Constraints:

1 <= s.length <= 105
s consists only of lowercase English letters.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
35,182/61.9K
Acceptance Rate
56.9%
Topics
Senior
String
Stack
Simulation
Weekly Contest 451
icon
Companies
Hint 1
Traverse the string from left to right and use a stack to perform the removals.
''')
