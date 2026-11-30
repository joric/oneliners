from lc import *

# https://leetcode.com/problems/ugly-number-iii/solutions/5574363/one-line-solution-by-mikposp-4ez9/?envType=daily-question&envId=2026-12-01

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def f(m):
            return m//a + m//b + m//c \
                    - m//lcm(a, b) - m//lcm(a, c) - m//lcm(b, c) \
                    + m//lcm(a, b, c) >= n

        l, r, res = 0, 2*10**9, 2*10**9
        while l <= r:
            m = l + (r-l)//2
            if f(m):
                res = m
                r = m - 1
            else:
                l = m + 1
        
        return res

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        return bisect_left(range(2*10**9),1,key=lambda m:m//a+m//b+m//c-m//lcm(a,b)-m//lcm(a,c)-m//lcm(b,c)+m//lcm(a,b,c)>=n)

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        return bisect_left(range(a*n),n,key=lambda m,l=lcm:m//a+m//b+m//c-m//l(a,b)-m//l(a,c)-m//l(b,c)+m//l(a,b,c))

test('''
1201. Ugly Number III
Medium
Topics
premium lock icon
Companies
Hint
An ugly number is a positive integer that is divisible by a, b, or c.

Given four integers n, a, b, and c, return the nth ugly number.

 

Example 1:

Input: n = 3, a = 2, b = 3, c = 5
Output: 4
Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.
Example 2:

Input: n = 4, a = 2, b = 3, c = 4
Output: 6
Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.
Example 3:

Input: n = 5, a = 2, b = 11, c = 13
Output: 10
Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.
 

Constraints:

1 <= n, a, b, c <= 109
1 <= a * b * c <= 1018
It is guaranteed that the result will be in range [1, 2 * 109].
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
48,609/150K
Acceptance Rate
32.4%
Topics
Senior
Math
Binary Search
Combinatorics
Number Theory
Least Common Multiple
Euclidean Algorithm
Greatest Common Divisor
Inclusion-Exclusion Principle
Weekly Contest 155
icon
Companies
Hint 1
Write a function f(k) to determine how many ugly numbers smaller than k. As f(k) is non-decreasing, try binary search.
Hint 2
Find all ugly numbers in [1, LCM(a, b, c)] (LCM is Least Common Multiple). Use inclusion-exclusion principle to expand the result.
Similar Questions
Ugly Number II
Medium
''')
