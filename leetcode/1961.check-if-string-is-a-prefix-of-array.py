from lc import *

# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/solutions/8642369/1-line-of-python-by-jordinario-a59c/?envType=daily-question&envId=2026-12-19

class Solution:
    def isPrefixString(self, s: str, w: list[str]) -> bool:
        return s in accumulate(w)

test('''
1961. Check If String Is a Prefix of Array
Solved
Easy
Topics
premium lock icon
Companies
Hint
Given a string s and an array of strings words, determine whether s is a prefix string of words.

A string s is a prefix string of words if s can be made by concatenating the first k strings in words for some positive k no larger than words.length.

Return true if s is a prefix string of words, or false otherwise.

 

Example 1:

Input: s = "iloveleetcode", words = ["i","love","leetcode","apples"]
Output: true
Explanation:
s can be made by concatenating "i", "love", and "leetcode" together.
Example 2:

Input: s = "iloveleetcode", words = ["apples","i","love","leetcode"]
Output: false
Explanation:
It is impossible to make s using a prefix of arr.
 

Constraints:

1 <= words.length <= 100
1 <= words[i].length <= 20
1 <= s.length <= 1000
words[i] and s consist of only lowercase English letters.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
92,221/173.7K
Acceptance Rate
53.1%
Topics
Mid Level
Array
Two Pointers
String
Weekly Contest 253
icon
Companies
Hint 1
There are only words.length prefix strings.
Hint 2
Create all of them and see if s is one of them.
Similar Questions
Count Prefixes of a Given String
Easy
''')
