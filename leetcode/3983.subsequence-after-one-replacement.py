from lc import *

# https://leetcode.com/problems/subsequence-after-one-replacement/?envType=daily-question&envId=2026-12-11

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        i = j = 0
        for c in t:
            j = max(j + (j < n and c == s[j]), i + 1)
            i += i < n and c == s[i]
        return j >= n

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        return[i:=0,j:=0,[(j:=max(j+(c in s[j:j+1]),i+1))==(i:=i+(c in s[i:i+1]))for c in t]]and j>=len(s)

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        return[b:=s,[(b:=b[c==b[:1]or s==b:])==(s:=s[c==s[:1]:])for c in t]]and not b

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        return[b:=s,[(b:=b[c==b[:1]or s==b:])>(s:=s[c==s[:1]:])for c in t]]and''==b

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        b=s;[(b:=b[c==b[:1]or s==b:])>(s:=s[c==s[:1]:])for c in t];return''==b

test('''
3983. Subsequence After One Replacement
Medium
Topics
premium lock icon
Companies
Hint
You are given two strings s and t consisting of lowercase English letters.

You may choose at most one index in s and replace the character at that index with any lowercase English letter.

Return true if it is possible to make s a subsequence of t; otherwise, return false.

 

Example 1:

Input: s = "cat", t = "chat"

Output: true

Explanation:

Replace s[1] from 'a' to 'h'. The resulting string is "cht".
"cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.
Example 2:

Input: s = "plane", t = "apple"

Output: false

Explanation:

The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
Even after replacing any one character in s, it is impossible to make s a subsequence of t.
 

Constraints:

1 <= s.length, t.length <= 105
s and t consist only of lowercase English letters.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
23,486/107.9K
Acceptance Rate
21.8%
Topics
Staff
Two Pointers
String
Weekly Contest 509
icon
Companies
Hint 1
If s.length > t.length, the answer is false.

Hint 2
First check whether s is already a subsequence of t.

Hint 3
For each index i in s, compute the earliest position in t after matching s[0..i-1], and the latest position in t before matching s[i+1..s.length - 1].

Hint 4
Try each index i of s as the character to replace. The characters before i and after i must still be matchable in order inside t, with at least one unused position between them for the replaced character.
''')
