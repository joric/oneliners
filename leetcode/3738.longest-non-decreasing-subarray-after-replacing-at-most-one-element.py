from lc import *

# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/solutions/7335599/python-3dp-by-chestnut890123-vj1d/?envType=daily-question&envId=2026-12-16

class Solution: # MLE
    def longestSubarray(self, a: List[int]) -> int:
        n=len(a)
        if n==1:
            return 1
        @cache
        def f(i,u,s):
            if i>=n or(a[i]<a[i-1]and u):
                return 0
            if s:
                if u:
                    return 1 + f(i+1, u, s)
                elif a[i]>=a[i-1]:
                    return max(1+f(i+1,u,s),2+f(i+2,1,s)if i+1<n and a[i+1]>=a[i-1]else 1)
                else:
                    return 2+f(i+2,1,s)if i+1<n and a[i+1]>=a[i-1]else 1
            else:
                return max(f(i+1,u,s),1+f(i+1,u,1),2+f(i+2,1,1))
        return f(0,0,0)

# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/solutions/7335029/javacpython-left-and-right-by-lee215-xjez/?envType=daily-question&envId=2026-12-16

class Solution:
    def longestSubarray(self, a: List[int]) -> int:
        n = len(a)
        l, r = [1] * n, [1] * n
        for i in range(1, n):
            if a[i - 1] <= a[i]:
                l[i] = l[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if a[i] <= a[i + 1]:
                r[i] = r[i + 1] + 1
        t = min(n, max(l) + 1)
        for i in range(1, n - 1):
            if a[i - 1] <= a[i + 1]:
                t = max(t, l[i - 1] + 1 + r[i + 1])
        return t

class Solution:
    def longestSubarray(self, a: List[int]) -> int:
        n=len(a);l=[1]*n;r=[1]*n;[setitem(l,i,l[i-1]+1)for i in range(1,n)if a[i-1]<=a[i]];[setitem(r,i,r[i+1]+1)for i in range(n-2,-1,-1)if a[i]<=a[i+1]];return max([min(n,max(l)+1)]+[l[i-1]+1+r[i+1]for i in range(1,n-1)if a[i-1]<=a[i+1]])

class Solution:
    def longestSubarray(self, a: List[int]) -> int:
        n=len(a);s=setitem;l=[1]*n;r=[1]*n;[s(l,i,l[i-1]+1)for i in range(1,n)if a[i-1]<=a[i]];[s(r,i,r[i+1]+1)for i in range(n-2,-1,-1)if a[i]<=a[i+1]];return max([min(n,max(l)+1)]+[l[i-1]+1+r[i+1]for i in range(1,n-1)if a[i-1]<=a[i+1]])

class Solution:
    def longestSubarray(self, a: List[int]) -> int:
        n=len(a);r,s=range,setitem;p=[1]*n;q=[1]*n;[s(p,i,p[i-1]+1)for i in r(1,n)if a[i-1]<=a[i]];[s(q,i,q[i+1]+1)for i in r(n-2,-1,-1)if a[i]<=a[i+1]];return max([min(n,max(p)+1)]+[p[i-1]+1+q[i+1]for i in r(1,n-1)if a[i-1]<=a[i+1]])

test('''
3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
Medium
Topics
premium lock icon
Companies
Hint
You are given an integer array nums.

You are allowed to replace at most one element in the array with any other integer value of your choice.

Return the length of the longest non-decreasing subarray that can be obtained after performing at most one replacement.

An array is said to be non-decreasing if each element is greater than or equal to its previous one (if it exists).

 

Example 1:

Input: nums = [1,2,3,1,2]

Output: 4

Explanation:

Replacing nums[3] = 1 with 3 gives the array [1, 2, 3, 3, 2].

The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.

Example 2:

Input: nums = [2,2,2,2,2]

Output: 5

Explanation:

All elements in nums are equal, so it is already non-decreasing and the entire nums forms a subarray of length 5.

 

Constraints:

1 <= nums.length <= 105
-109 <= nums[i] <= 109​​​​​​​
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
18,478/77.1K
Acceptance Rate
24.0%
Topics
icon
Companies
Hint 1
Use prefix and suffix arrays
Hint 2
Create a prefix array where pref[i] denotes the maximum-length non-decreasing subarray ending at i
Hint 3
Create a suffix array where suff[i] denotes the maximum-length non-decreasing subarray starting at i
Hint 4
Let the initial maximum be max(max(pref), max(suff))
Hint 5
For each index i, try to combine the prefix ending at i - 1 and the suffix starting at i + 1 if possible; also consider the maximum without combining them
''')
