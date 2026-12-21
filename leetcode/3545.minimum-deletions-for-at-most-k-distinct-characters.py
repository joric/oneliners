from lc import *

# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/solutions/6733953/python-one-line-by-ante-ao31/?envType=daily-question&envId=2026-12-22

class Solution:
    def minDeletion(self, s, k):
        return sum(sorted(Counter(s).values())[:-k])

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c=Counter(s);return sum(nsmallest(len(c)-k,c.values()))

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        return sum(sorted(map(s.count,{*s}))[:-k])

test('''
3545. Minimum Deletions for At Most K Distinct Characters
Easy
Topics
premium lock icon
Companies
Hint
You are given a string s consisting of lowercase English letters, and an integer k.

Your task is to delete some (possibly none) of the characters in the string so that the number of distinct characters in the resulting string is at most k.

Return the minimum number of deletions required to achieve this.

 

Example 1:

Input: s = "abc", k = 2

Output: 1

Explanation:

s has three distinct characters: 'a', 'b' and 'c', each with a frequency of 1.
Since we can have at most k = 2 distinct characters, remove all occurrences of any one character from the string.
For example, removing all occurrences of 'c' results in at most k distinct characters. Thus, the answer is 1.
Example 2:

Input: s = "aabb", k = 2

Output: 0

Explanation:

s has two distinct characters ('a' and 'b') with frequencies of 2 and 2, respectively.
Since we can have at most k = 2 distinct characters, no deletions are required. Thus, the answer is 0.
Example 3:

Input: s = "yyyzz", k = 1

Output: 2

Explanation:

s has two distinct characters ('y' and 'z') with frequencies of 3 and 2, respectively.
Since we can have at most k = 1 distinct character, remove all occurrences of any one character from the string.
Removing all 'z' results in at most k distinct characters. Thus, the answer is 2.
 

Constraints:

1 <= s.length <= 16
1 <= k <= 16
s consists only of lowercase English letters.

 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
46,539/64.2K
Acceptance Rate
72.5%
Topics
Mid Level
Hash Table
String
Greedy
Sorting
Counting
Weekly Contest 449
icon
Companies
Hint 1
Compute the frequency of each character in s and collect these into a list counts.
Hint 2
Sort counts in ascending order.
Hint 3
Let d = (number of distinct characters) – k. If d <= 0, return 0.
Hint 4
Otherwise, the minimum deletions is the sum of the first d entries in counts (removing the d least-frequent characters).
''')
