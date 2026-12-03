from lc import *

# https://leetcode.com/problems/smallest-string-with-swaps/description/?envType=daily-question&envId=2026-12-02

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        class UF:
            def __init__(self, n): self.p = list(range(n))
            def union(self, x, y): self.p[self.find(x)] = self.find(y)
            def find(self, x):
                if x != self.p[x]: self.p[x] = self.find(self.p[x])
                return self.p[x]
        uf, res, m = UF(len(s)), [], defaultdict(list)
        for x,y in pairs: 
            uf.union(x,y)
        for i in range(len(s)): 
            m[uf.find(i)].append(s[i])
        for comp_id in m.keys(): 
            m[comp_id].sort(reverse=True)
        for i in range(len(s)): 
            res.append(m[uf.find(i)].pop())
        return ''.join(res)


class Solution: # MLE
    def smallestStringWithSwaps(self, s: str, p: List[List[int]]) -> str:
        c=t=range(len(s));[c:=[(i,c[v])[i==c[u]]for i in c]for u,v in p];return''.join(sorted(s[j]for j in t if c[j]==c[i])[c[:i].count(c[i])]for i in t)

class Solution: # TLE
    def smallestStringWithSwaps(self, s: str, p: List[List[int]]) -> str:
        c=t=range(len(s));all(c:=[(i,c[v])[i==c[u]]for i in c]for u,v in p);return''.join(sorted(s[j]for j in t if c[j]==c[i])[c[:i].count(c[i])]for i in t)

class Solution:
    def smallestStringWithSwaps(self, s: str, p: List[List[int]]) -> str:
        d=[[i]for i in range(len(s))];[x is y or[setitem(d,i,y)or y.append(i)for i in x]for u,v in p for x,y in[sorted((d[u],d[v]),key=len)]];return''.join(x for _,x in sorted(q for i,g in enumerate(d)if g[0]==i for q in zip(sorted(g),sorted(s[j]for j in g))))

class Solution:
    def smallestStringWithSwaps(self, s: str, p: List[List[int]]) -> str:
        o=sorted;t=range(len(s));d=[[i]for i in t];[x is y or[setitem(d,i,y)or y.append(i)for i in x]for u,v in p for x,y in[o((d[u],d[v]),key=len)]];return''.join(c[1]for _,c in o(zip(o(t,key=lambda i:id(d[i])),o(zip(map(id,d),s)))))

class Solution:
    def smallestStringWithSwaps(self, s: str, p: List[List[int]]) -> str:
        o=sorted;t=range(len(s));d=[{i}for i in t];[x is y or[y.add(i)for i in x for d[i]in[y]]for u,v in p for x,y in[o((d[u],d[v]),key=len)]];return''.join(c[1]for _,c in o(zip(o(t,key=lambda i:id(d[i])),o(zip(map(id,d),s)))))

test('''
1202. Smallest String With Swaps
Solved
Medium
Topics
premium lock icon
Companies
Hint
You are given a string s, and an array of pairs of indices in the string pairs where pairs[i] = [a, b] indicates 2 indices(0-indexed) of the string.

You can swap the characters at any pair of indices in the given pairs any number of times.

Return the lexicographically smallest string that s can be changed to after using the swaps.

 

Example 1:

Input: s = "dcab", pairs = [[0,3],[1,2]]
Output: "bacd"

Explaination: 
Swap s[0] and s[3], s = "bcad"
Swap s[1] and s[2], s = "bacd"
Example 2:

Input: s = "dcab", pairs = [[0,3],[1,2],[0,2]]
Output: "abcd"

Explaination: 
Swap s[0] and s[3], s = "bcad"
Swap s[0] and s[2], s = "acbd"
Swap s[1] and s[2], s = "abcd"
Example 3:

Input: s = "cba", pairs = [[0,1],[1,2]]
Output: "abc"

Explaination: 
Swap s[0] and s[1], s = "bca"
Swap s[1] and s[2], s = "bac"
Swap s[0] and s[1], s = "abc"
 

Constraints:

1 <= s.length <= 10^5
0 <= pairs.length <= 10^5
0 <= pairs[i][0], pairs[i][1] < s.length
s only contains lower case English letters.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
158,791/259.1K
Acceptance Rate
61.3%
Topics
Staff
Array
Hash Table
String
Depth-First Search
Breadth-First Search
Union-Find
Sorting
Weekly Contest 155
icon
Companies
Hint 1
Think of it as a graph problem.
Hint 2
Consider the pairs as connected nodes in the graph, what can you do with a connected component of indices ?
Hint 3
We can sort each connected component alone to get the lexicographically minimum string.
Similar Questions
Minimize Hamming Distance After Swap Operations
Medium
Process Restricted Friend Requests
Hard
Largest Number After Digit Swaps by Parity
Easy
Lexicographically Smallest Beautiful String
Hard
Make Lexicographically Smallest Array by Swapping Elements
Medium
''')
