from lc import *

# https://leetcode.com/problems/replace-all-digits-with-characters/solutions/1563506/python-2-simple-solution-one-line-by-tov-7uxu/?envType=daily-question&envId=2026-12-13

class Solution:
    def replaceDigits(self, s: str) -> str:
        for i in range(1, len(s), 2):
            s = s[:i] + chr(ord(s[i-1]) + int(s[i])) + s[i + 1:]
        return s

class Solution:
    def replaceDigits(self, s: str) -> str:
        return''.join([chr(ord(s[i-1]) + int(s[i])) if s[i].isdigit() else s[i] for i in range(len(s))])

class Solution:
    def replaceDigits(self, s: str) -> str:
        return''.join(chr(p:=x>'9'and ord(x)or p+int(x))for x in s)

test('''
1844. Replace All Digits with Characters
Easy
Topics
premium lock icon
Companies
Hint
You are given a 0-indexed string s that has lowercase English letters in its even indices and digits in its odd indices.

You must perform an operation shift(c, x), where c is a character and x is a digit, that returns the xth character after c.

For example, shift('a', 5) = 'f' and shift('x', 0) = 'x'.
For every odd index i, you want to replace the digit s[i] with the result of the shift(s[i-1], s[i]) operation.

Return s after replacing all digits. It is guaranteed that shift(s[i-1], s[i]) will never exceed 'z'.

Note that shift(c, x) is not a preloaded function, but an operation to be implemented as part of the solution.

 

Example 1:

Input: s = "a1c1e1"
Output: "abcdef"
Explanation: The digits are replaced as follows:
- s[1] -> shift('a',1) = 'b'
- s[3] -> shift('c',1) = 'd'
- s[5] -> shift('e',1) = 'f'
Example 2:

Input: s = "a1b2c3d4e"
Output: "abbdcfdhe"
Explanation: The digits are replaced as follows:
- s[1] -> shift('a',1) = 'b'
- s[3] -> shift('b',2) = 'd'
- s[5] -> shift('c',3) = 'f'
- s[7] -> shift('d',4) = 'h'
 

Constraints:

1 <= s.length <= 100
s consists only of lowercase English letters and digits.
shift(s[i-1], s[i]) <= 'z' for all odd indices i.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
124,385/149.8K
Acceptance Rate
83.0%
Topics
Mid Level
String
Biweekly Contest 51
icon
Companies
Hint 1
We just need to replace every even positioned character with the character s[i] positions ahead of the character preceding it
Hint 2
Get the position of the preceeding character in alphabet then advance it s[i] positions and get the character at that position
Similar Questions
Shifting Letters
Medium
''')
