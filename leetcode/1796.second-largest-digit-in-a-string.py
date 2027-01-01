from lc import *

# https://leetcode.com/problems/second-largest-digit-in-a-string/solutions/4040259/one-line-solution-by-xxxxkav-u82l/?envType=daily-question&envId=2027-01-02

class Solution:
    def secondHighest(self, s: str) -> int:
        return int(sorted(set(s) & set(string.digits) | {"-1", "-01"})[-2])

# https://leetcode.com/problems/second-largest-digit-in-a-string/solutions/1161145/python-one-line-solution-without-sorting-36up/?envType=daily-question&envId=2027-01-02

class Solution:
    def secondHighest(self, s: str) -> int:
        return max(set([char for char in s if char.isdigit()]) - {max([char for char in s if char.isdigit()])}) if len(set([char for char in s if char.isdigit()])) > 1 else -1

# https://leetcode.com/problems/second-largest-digit-in-a-string/solutions/4156316/one-line-solution-by-artembaykov-1k9x/?envType=daily-question&envId=2027-01-02

class Solution:
    def secondHighest(self, s: str) -> int:
        l = set([int(x) for x in list(s) if x.isdigit()])
        return -1 if len(l) < 2 else sorted(l)[-2]

# POTD 2027-01-02

class Solution:
    def secondHighest(self, s: str) -> int:
        return ord(findall(f'[/{s}]','//'+digits)[-2])-48

class Solution:
    def secondHighest(self, s: str) -> int:
        return int([-1,-1,*filter(s.count,digits)][-2])

# kotlin

'''
class Solution {
    fun secondHighest(s: String): Int {
        return"9876543210//".filter{it in "$s/"}[1]-'0'
    }
}
'''

test('''
1796. Second Largest Digit in a String
Easy
Topics
premium lock icon
Companies
Hint
Given an alphanumeric string s, return the second largest numerical digit that appears in s, or -1 if it does not exist.

An alphanumeric string is a string consisting of lowercase English letters and digits.

 

Example 1:

Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
Example 2:

Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second largest digit. 
 

Constraints:

1 <= s.length <= 500
s consists of only lowercase English letters and digits.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
127,367/228.1K
Acceptance Rate
55.8%
Topics
Mid Level
Hash Table
String
Biweekly Contest 48
icon
Companies
Hint 1
First of all, get the distinct characters since we are only interested in those
Hint 2
Let's note that there might not be any digits.
Similar Questions
Remove Digit From Number to Maximize Result
Easy
''')
