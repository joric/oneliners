from lc import *

# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/solutions/7649165/short-python-groupby-solution-by-vincent-avvp/?envType=daily-question&envId=2026-12-17

class Solution:
    def longestArithmetic(self, a: List[int]) -> int:
        def f(p):
            t, n = max([e[1] for e in p])+1, len(p)
            for i in range(n-2):
                c = p[i][1]
                if p[i+1][0]+p[i+2][0]==p[i][0]*2 and p[i+1][1]==p[i+2][1]==1:
                    c += 2
                    if i+3<n and p[i][0]==p[i+3][0]:
                        c += p[i+3][1]
                t = max(t, c)
            return t+1
        return min(max(f(p:=[[x,len([*g])]for x,g in groupby([y-x for x,y in zip(a,a[1:])])]),f(p[::-1])),len(a))

class Solution:
    def longestArithmetic(self,a:List[int])->int:
        f=lambda p:max(max(x[1]for x in p)+1,max((p[i][1]+2+(p[i+3][1]if i+3<len(p)and p[i][0]==p[i+3][0]else 0)for i in range(len(p)-2)if p[i+1][0]+p[i+2][0]==2*p[i][0]and p[i+1][1]==p[i+2][1]==1),default=0))+1;return min(len(a),max(f(p:=[[x,len([*g])]for x,g in groupby(y-x for x,y in zip(a,a[1:]))]),f(p[::-1])))

class Solution:
    def longestArithmetic(self,a:List[int])->int:
        return min(len(a),2+max((l:=(g:=lambda b,c=0:[c:=c*(x==y)+1for x,y in zip([a]+b,b)])(b:=[.1,*map(sub,a[1:],a),.1]))+[1+(2*w==x+y)*p+q*(2*z==x+y)for w,p,x,y,z,q in zip(b,l,b[1:],b[2:],b[3:],g(b[::-1])[-4::-1])]))

class Solution:
    def longestArithmetic(self,a:List[int])->int:
        g=lambda b,c=0:[c:=c*(x==y)+1for x,y in zip([a]+b,b)];l=g(b:=[.1,*map(sub,a[1:],a),.1]);return min(len(a),2+max(l+[1+(2*w==x+y)*p+q*(2*z==x+y)for w,p,x,y,z,q in zip(b,l,b[1:],b[2:],b[3:],g(b[::-1])[-4::-1])]))

test('''
3872. Longest Arithmetic Sequence After Changing At Most One Element
Medium
Topics
premium lock icon
Companies
Hint
You are given an integer array nums.

A subarray is arithmetic if the difference between consecutive elements in the subarray is constant.

You can replace at most one element in nums with any integer. Then, you select an arithmetic subarray from nums.

Return an integer denoting the maximum length of the arithmetic subarray you can select.

 

Example 1:

Input: nums = [9,7,5,10,1]

Output: 5

Explanation:

Replace nums[3] = 10 with 3. The array becomes [9, 7, 5, 3, 1].
Select the subarray [9, 7, 5, 3, 1], which is arithmetic because consecutive elements have a common difference of -2.
Example 2:

Input: nums = [1,2,6,7]

Output: 3

Explanation:

Replace nums[0] = 1 with -2. The array becomes [-2, 2, 6, 7].
Select the subarray [-2, 2, 6, 7], which is arithmetic because consecutive elements have a common difference of 4.
 

Constraints:

4 <= nums.length <= 105
1 <= nums[i] <= 105
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
12,494/56.5K
Acceptance Rate
22.1%
Topics
Staff
Array
Enumeration
Weekly Contest 493
icon
Companies
Hint 1
Precompute L[i] = length of longest arithmetic subarray ending at i using fixed differences.
Hint 2
Precompute R[i] = length of longest arithmetic subarray starting at i.
Hint 3
For each index i as the replaced element, check if neighbors allow a common difference d = (nums[i+1] - nums[i-1]) / 2 and combine L[i-1] and R[i+1].
Hint 4
Also consider extending only left or only right, and take the maximum over all positions.
''')
