from lc import *

# https://leetcode.com/problems/process-restricted-friend-requests/?envType=daily-question&envId=2026-11-29

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = {i: i for i in range(n)}
        res = []
        def find(i):
            if i != uf[i]:
                uf[i] = find(uf[i])
            return uf[i]
        for i, j in requests:
            success = True
            pi, pj = find(i), find(j)
            if pi != pj:
                for x, y in restrictions:
                    px, py = find(x), find(y)
                    if (px, py) == (pi, pj) or (px, py) == (pj, pi):
                        success = False
                        break
            if success:
                uf[pj] = pi
            res.append(success)
        return res

# unicode find

class Solution:
    def friendRequests(self, n: int, r: list[list[int]], q: list[list[int]]) -> list[bool]:
        t=''.join(map(chr,range(n)));return[all({t[x],t[y]}!={t[u],t[v]}for x,y in r)and''<(t:=t.replace(t[u],t[v]))for u,v in q]

class Solution:
    def friendRequests(self, n: int, r: list[list[int]], q: list[list[int]]) -> list[bool]:
        t='%c'*n%(*range(n),);return[(c:=t.replace(t[u],t[v]))and all(c[x]!=c[y]for x,y in r)and''<(t:=c)for u,v in q]

class Solution:
    def friendRequests(self, n: int, r: list[list[int]], q: list[list[int]]) -> list[bool]:
        t=c='%c'*n%(*range(n),);return[all((c:=t.replace(t[u],t[v]))[x]!=c[y]for x,y in r)and''<(t:=c)for u,v in q]

class Solution:
    def friendRequests(self, n: int, r: list[list[int]], q: list[list[int]]) -> list[bool]:
        t=c='%c'*n%(*range(n),);return[all((c:=t.replace(t[u],t[v]))[x]!=c[y]for x,y in r)>0!=(t:=c)for u,v in q]

class Solution:
    def friendRequests(self, n: int, r: list[list[int]], q: list[list[int]]) -> list[bool]:
        t=range(n);return[all(c[x]-c[y]for x,y in r)>0!=(t:=c)for u,v in q if(c:=[(i,t[v])[i==t[u]]for i in t])]

test('''
2076. Process Restricted Friend Requests
Hard
Topics
premium lock icon
Companies
Hint
You are given an integer n indicating the number of people in a network. Each person is labeled from 0 to n - 1.

You are also given a 0-indexed 2D integer array restrictions, where restrictions[i] = [xi, yi] means that person xi and person yi cannot become friends, either directly or indirectly through other people.

Initially, no one is friends with each other. You are given a list of friend requests as a 0-indexed 2D integer array requests, where requests[j] = [uj, vj] is a friend request between person uj and person vj.

A friend request is successful if uj and vj can be friends. Each friend request is processed in the given order (i.e., requests[j] occurs before requests[j + 1]), and upon a successful request, uj and vj become direct friends for all future friend requests.

Return a boolean array result, where each result[j] is true if the jth friend request is successful or false if it is not.

Note: If uj and vj are already direct friends, the request is still successful.

 

Example 1:

Input: n = 3, restrictions = [[0,1]], requests = [[0,2],[2,1]]
Output: [true,false]
Explanation:
Request 0: Person 0 and person 2 can be friends, so they become direct friends. 
Request 1: Person 2 and person 1 cannot be friends since person 0 and person 1 would be indirect friends (1--2--0).
Example 2:

Input: n = 3, restrictions = [[0,1]], requests = [[1,2],[0,2]]
Output: [true,false]
Explanation:
Request 0: Person 1 and person 2 can be friends, so they become direct friends.
Request 1: Person 0 and person 2 cannot be friends since person 0 and person 1 would be indirect friends (0--2--1).
Example 3:

Input: n = 5, restrictions = [[0,1],[1,2],[2,3]], requests = [[0,4],[1,2],[3,1],[3,4]]
Output: [true,false,true,false]
Explanation:
Request 0: Person 0 and person 4 can be friends, so they become direct friends.
Request 1: Person 1 and person 2 cannot be friends since they are directly restricted.
Request 2: Person 3 and person 1 can be friends, so they become direct friends.
Request 3: Person 3 and person 4 cannot be friends since person 0 and person 1 would be indirect friends (0--4--3--1).
 

Constraints:

2 <= n <= 1000
0 <= restrictions.length <= 1000
restrictions[i].length == 2
0 <= xi, yi <= n - 1
xi != yi
1 <= requests.length <= 1000
requests[j].length == 2
0 <= uj, vj <= n - 1
uj != vj
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
29,960/47.9K
Acceptance Rate
62.5%
Topics
Senior Staff
Union-Find
Graph Theory
Weekly Contest 267
icon
Companies
Hint 1
For each request, we could loop through all restrictions. Can you think of doing a check-in close to O(1)?
Hint 2
Could you use Union Find?
Similar Questions
Number of Islands II
Hard
Smallest String With Swaps
Medium
Maximum Employees to Be Invited to a Meeting
Hard
''')
