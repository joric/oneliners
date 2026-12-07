from lc import *

# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/solutions/8636992/string-matching-by-l8q4-xc40/?envType=daily-question&envId=2026-12-07

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if "HHH" in hamsters or "." not in hamsters or hamsters[:2] == "HH" or hamsters[-2:] == "HH":
            return -1
        return hamsters.count("H") - hamsters.count("H.H")

# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/solutions/8052320/2-methods-1-liner-beats-100-greedy-patte-mkby/?envType=daily-question&envId=2026-12-07

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return -1 if "HHH" in "H" + hamsters + "H" else hamsters.count("H") - hamsters.count("H.H")

class Solution:
    def minimumBuckets(self, h: str) -> int:
        return-1 if'HHH'in'H'+h+'H'else h.count('H')-h.count('H.H')

class Solution: # MLE
    def minimumBuckets(self, h: str) -> int:
        return-('HHH'in'H%sH'%h)|re.subn('H.H|H',h,h)[1]

class Solution:
    def minimumBuckets(self, h: str) -> int:
        return-('HHH'in'H%sH'%h)|re.subn('H.H|H','',h)[1]

test('''
2086. Minimum Number of Food Buckets to Feed the Hamsters
Medium
Topics
premium lock icon
Companies
Hint
You are given a 0-indexed string hamsters where hamsters[i] is either:

'H' indicating that there is a hamster at index i, or
'.' indicating that index i is empty.
You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index i can be fed if you place a food bucket at index i - 1 and/or at index i + 1.

Return the minimum number of food buckets you should place at empty indices to feed all the hamsters or -1 if it is impossible to feed all of them.

 

Example 1:


Input: hamsters = "H..H"
Output: 2
Explanation: We place two food buckets at indices 1 and 2.
It can be shown that if we place only one food bucket, one of the hamsters will not be fed.
Example 2:


Input: hamsters = ".H.H."
Output: 1
Explanation: We place one food bucket at index 2.
Example 3:


Input: hamsters = ".HHH."
Output: -1
Explanation: If we place a food bucket at every empty index as shown, the hamster at index 2 will not be able to eat.
 

Constraints:

1 <= hamsters.length <= 105
hamsters[i] is either'H' or '.'.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
36,689/72.5K
Acceptance Rate
50.6%
Topics
Senior
String
Dynamic Programming
Greedy
Biweekly Contest 66
icon
Companies
Hint 1
When is it impossible to feed all the hamsters?
Hint 2
When one or more hamsters do not have an empty space adjacent to it.
Hint 3
Assuming all previous hamsters are fed. If there is a hamster at index i and you are able to place a bucket at index i - 1 or i + 1, where should you put it?
Hint 4
It is always better to place a bucket at index i + 1 because it can feed the next hamster as well.
Similar Questions
Maximum Number of People That Can Be Caught in Tag
Medium
Brightest Position on Street
Medium
''')
