from lc import *

# https://leetcode.com/problems/match-substring-after-replacement/description/?envType=daily-question&envId=2026-12-09

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        m = defaultdict(set)        
        for f,d in mappings: m[f].add(d)
        def match(index):
            for i, c in enumerate(sub):
                if c != s[index] and s[index] not in m[c]:  return False
                index += 1            
            return True

        return any(match(i) for i in range(len(s) - len(sub) + 1))

class Solution:
    def matchReplacement(self, s: str, t: str, m: List[List[str]]) -> bool:
        p = defaultdict(set)
        for u,v in m:
            p[u].add(v)
        def f(i):
            for c in t:
                if c != s[i] and s[i] not in p[c]:  return False
                i += 1
            return True
        return any(f(i)for i in range(len(s)-len(t)+1))

class Solution:
    def matchReplacement(self, s: str, t: str, m: List[List[str]]) -> bool:
        return[]<findall(''.join(f'[{c,*{v*(u==c)for u,v in m}}]'for c in t),s)

test('''
2301. Match Substring After Replacement
Hard
Topics
premium lock icon
Companies
Hint
You are given two strings s and sub. You are also given a 2D character array mappings where mappings[i] = [oldi, newi] indicates that you may perform the following operation any number of times:

Replace a character oldi of sub with newi.
Each character in sub cannot be replaced more than once.

Return true if it is possible to make sub a substring of s by replacing zero or more characters according to mappings. Otherwise, return false.

A substring is a contiguous non-empty sequence of characters within a string.

 

Example 1:

Input: s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
Output: true
Explanation: Replace the first 'e' in sub with '3' and 't' in sub with '7'.
Now sub = "l3e7" is a substring of s, so we return true.
Example 2:

Input: s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
Output: false
Explanation: The string "f00l" is not a substring of s and no replacements can be made.
Note that we cannot replace '0' with 'o'.
Example 3:

Input: s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
Output: true
Explanation: Replace the first and second 'e' in sub with '3' and 'd' in sub with 'b'.
Now sub = "l33tb" is a substring of s, so we return true.

 

Constraints:

1 <= sub.length <= s.length <= 5000
0 <= mappings.length <= 1000
mappings[i].length == 2
oldi != newi
s and sub consist of uppercase and lowercase English letters and digits.
oldi and newi are either uppercase or lowercase English letters or digits.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
19,395/44K
Acceptance Rate
44.1%
Topics
Senior Staff
Array
Hash Table
String
String Matching
Biweekly Contest 80
icon
Companies
Hint 1
Enumerate all substrings of s with the same length as sub, and compare each substring to sub for equality.
Hint 2
How can you quickly tell if a character of s can result from replacing the corresponding character in sub?
Similar Questions
Design Add and Search Words Data Structure
Medium
Number of Subarrays That Match a Pattern II
Hard
''')
