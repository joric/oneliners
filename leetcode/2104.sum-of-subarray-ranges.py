from lc import *

# https://leetcode.com/problems/sum-of-subarray-ranges/solutions/2343727/python-3-one-line-with-accumulate-by-l1n-aotq/?envType=daily-question&envId=2026-12-20

class Solution:
    def subArrayRanges(self, a: List[int]) -> int:
        return sum(sum(map(sub,accumulate(a[i:],max),accumulate(a[i:],min)))for i in range(len(a)))

class Solution:
    def subArrayRanges(self, a: List[int]) -> int:
        return sum(sum(accumulate(b[i:],max))for b in(a,[*map(neg,a)])for i in range(999))

class Solution:
    def subArrayRanges(self, a: List[int]) -> int:
        return sum(sum(accumulate(map(g,a[i:]),max))for g in(int,neg)for i in range(999))

class Solution:
    def subArrayRanges(self, a: List[int]) -> int:
        return sum(sum(accumulate(a,max))-sum(accumulate(a,min))+0*a.pop(0)for _ in[*a])

class Solution:
    def subArrayRanges(self, a: List[int]) -> int:
        return sum(sub(*[sum(accumulate(a,f))for f in(max,min)])+0*a.pop(0)for _ in[*a])

class Solution:
    def subArrayRanges(self, a: List[int]) -> int:
        e=accumulate;return sum(sum(e(a,max))-sum(e(a,min))+0*a.pop(0)for _ in[*a])

test('''
2104. Sum of Subarray Ranges
Medium
Topics
premium lock icon
Companies
Hint
You are given an integer array nums. The range of a subarray of nums is the difference between the largest and smallest element in the subarray.

Return the sum of all subarray ranges of nums.

A subarray is a contiguous non-empty sequence of elements within an array.

 

Example 1:

Input: nums = [1,2,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0 
[2], range = 2 - 2 = 0
[3], range = 3 - 3 = 0
[1,2], range = 2 - 1 = 1
[2,3], range = 3 - 2 = 1
[1,2,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.
Example 2:

Input: nums = [1,3,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0
[3], range = 3 - 3 = 0
[3], range = 3 - 3 = 0
[1,3], range = 3 - 1 = 2
[3,3], range = 3 - 3 = 0
[1,3,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 2 + 0 + 2 = 4.
Example 3:

Input: nums = [4,-2,-3,4,1]
Output: 59
Explanation: The sum of all subarray ranges of nums is 59.
 

Constraints:

1 <= nums.length <= 1000
-109 <= nums[i] <= 109
 

Follow-up: Could you find a solution with O(n) time complexity?

 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
274,146/440.1K
Acceptance Rate
62.3%
Topics
Senior
Array
Stack
Monotonic Stack
Weekly Contest 271
icon
Companies
Hint 1
Can you get the max/min of a certain subarray by using the max/min of a smaller subarray within it?
Hint 2
Notice that the max of the subarray from index i to j is equal to max of (max of the subarray from index i to j-1) and nums[j].
Similar Questions
Next Greater Element I
Easy
Sum of Subarray Minimums
Medium
Number of Visible People in a Queue
Hard
Count Number of Homogenous Substrings
Medium
Sum of Total Strength of Wizards
Hard
''')
