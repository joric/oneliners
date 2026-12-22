from lc import *

# https://leetcode.com/problems/total-appeal-of-a-string/solutions/1996390/javacpython-easy-and-concise-with-explan-mt5n/?envType=daily-question&envId=2026-12-23

class Solution:
    def appealSum(self, s: str) -> int:
        p = {}
        t = 0
        for i,c in enumerate(s):
            p[c] = i+1
            t += sum(p.values())
        return t

class Solution:
    def appealSum(self, s: str) -> int:
        return sum(accumulate(i-s.rfind(c,0,i)for i,c in enumerate(s)))

test('''
2262. Total Appeal of A String
Hard
Topics
premium lock icon
Companies
Hint
The appeal of a string is the number of distinct characters found in the string.

For example, the appeal of "abbca" is 3 because it has 3 distinct characters: 'a', 'b', and 'c'.
Given a string s, return the total appeal of all of its substrings.

A substring is a contiguous sequence of characters within a string.

 

Example 1:

Input: s = "abbca"
Output: 28
Explanation: The following are the substrings of "abbca":
- Substrings of length 1: "a", "b", "b", "c", "a" have an appeal of 1, 1, 1, 1, and 1 respectively. The sum is 5.
- Substrings of length 2: "ab", "bb", "bc", "ca" have an appeal of 2, 1, 2, and 2 respectively. The sum is 7.
- Substrings of length 3: "abb", "bbc", "bca" have an appeal of 2, 2, and 3 respectively. The sum is 7.
- Substrings of length 4: "abbc", "bbca" have an appeal of 3 and 3 respectively. The sum is 6.
- Substrings of length 5: "abbca" has an appeal of 3. The sum is 3.
The total sum is 5 + 7 + 7 + 6 + 3 = 28.
Example 2:

Input: s = "code"
Output: 20
Explanation: The following are the substrings of "code":
- Substrings of length 1: "c", "o", "d", "e" have an appeal of 1, 1, 1, and 1 respectively. The sum is 4.
- Substrings of length 2: "co", "od", "de" have an appeal of 2, 2, and 2 respectively. The sum is 6.
- Substrings of length 3: "cod", "ode" have an appeal of 3 and 3 respectively. The sum is 6.
- Substrings of length 4: "code" has an appeal of 4. The sum is 4.
The total sum is 4 + 6 + 6 + 4 = 20.
 

Constraints:

1 <= s.length <= 105
s consists of lowercase English letters.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
50,049/87.7K
Acceptance Rate
57.1%
Topics
Senior Staff
Hash Table
String
Dynamic Programming
Weekly Contest 291
icon
Companies
Hint 1
Consider the set of substrings that end at a certain index i. Then, consider a specific alphabetic character. How do you count the number of substrings ending at index i that contain that character?
Hint 2
The number of substrings that contain the alphabetic character is equivalent to 1 plus the index of the last occurrence of the character before index i + 1.
Hint 3
The total appeal of all substrings ending at index i is the total sum of the number of substrings that contain each alphabetic character.
Hint 4
To find the total appeal of all substrings, we simply sum up the total appeal for each index.
Similar Questions
Count Unique Characters of All Substrings of a Given String
Hard
Count Vowel Substrings of a String
Easy
Vowels of All Substrings
Medium
Find the Median of the Uniqueness Array
Hard
''')
