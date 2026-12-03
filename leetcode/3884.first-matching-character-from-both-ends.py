from lc import *

# https://leetcode.com/problems/first-matching-character-from-both-ends/solutions/7713552/python-one-line-by-ante-exay/?envType=daily-question&envId=2026-12-04

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        return min((i for i in range(len(s))if s[i]==s[len(s)-i-1]),default=-1)

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        return bytes(map(eq,s,s[::-1])).find(1)

test('''
3884. First Matching Character From Both Ends
Easy
Topics
premium lock icon
Companies
Hint
You are given a string s of length n consisting of lowercase English letters.

Return the smallest index i such that s[i] == s[n - i - 1].

If no such index exists, return -1.

 

Example 1:

Input: s = "abcacbd"

Output: 1

Explanation:

At index i = 1, s[1] and s[5] are both 'b'.

No smaller index satisfies the condition, so the answer is 1.

Example 2:

Input: s = "abc"

Output: 1

Explanation:

​​​​​​​At index i = 1, the two compared positions coincide, so both characters are 'b'.

No smaller index satisfies the condition, so the answer is 1.

Example 3:

Input: s = "abcdab"

Output: -1

Explanation:

​​​​​​​For every index i, the characters at positions i and n - i - 1 are different.

Therefore, no valid index exists, so the answer is -1.

 

Constraints:

1 <= n == s.length <= 100
s consists of lowercase English letters.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
66,085/80.8K
Acceptance Rate
81.8%
Topics
Mid Level
Two Pointers
String
Weekly Contest 495
icon
Companies
Hint 1
Use two pointers
''')
