from lc import *

# https://leetcode.com/problems/valid-arrangement-of-pairs/submissions/1466135864/?envType=daily-question&envId=2026-12-06

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        g = defaultdict(list)  # graph
        din, dout = Counter(), Counter()  #in degree, out degree
        for u, v in pairs:
            g[u].append(v)
            dout[u] += 1
            din[v] += 1

        S = pairs[0][0]  # Start anywhere if it's an Eulerian cycle.
        for p in dout:
            if dout[p] - din[p] == 1:  # It's an Eulerian trail. Have to start here
                S = p
                break
        
        # Hierholzer's Algorithm:
        route = []
        st = [S]
        while st:
            while g[st[-1]]:
                st.append(g[st[-1]].pop())
            route.append(st.pop())
        route.reverse()
        return [[route[i], route[i+1]] for i in range(len(route)-1)]

# https://leetcode.com/problems/valid-arrangement-of-pairs/solutions/4044882/tried-2-methods-to-solveusing-algorithm-kss87/?envType=daily-question&envId=2026-12-06

class Solution:
    def validArrangement(self, p: List[List[int]]) -> List[List[int]]:
        g = defaultdict(list)
        d = defaultdict(int)
        for u,v in p:
            g[u].append(v)
            d[u] += 1
            d[v] -= 1
        for t in d:
            if d[t]==1:
                break
        r = []
        def f(u):
            while g[u]:
                c = g[u].pop()
                f(c)
            r.append(u)
        f(t)
        r.reverse()
        return [[r[i],r[i+1]]for i in range(len(r)-1)]

class Solution:
    def validArrangement(self, p: List[List[int]]) -> List[List[int]]:
        g=defaultdict(list);r=[];a,b=map(Counter,zip(*p));[g[v].append(u)for u,v in p];return(f:=lambda u:[(f(v:=g[u].pop()),r.append([v,u]))for _ in iter(lambda:g[u],[])])(min(b-a or g))and r

test('''
2097. Valid Arrangement of Pairs
Solved
Hard
Topics
premium lock icon
Companies
Hint
You are given a 0-indexed 2D integer array pairs where pairs[i] = [starti, endi]. An arrangement of pairs is valid if for every index i where 1 <= i < pairs.length, we have endi-1 == starti.

Return any valid arrangement of pairs.

Note: The inputs will be generated such that there exists a valid arrangement of pairs.

 

Example 1:

Input: pairs = [[5,1],[4,5],[11,9],[9,4]]
Output: [[11,9],[9,4],[4,5],[5,1]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 9 == 9 = start1 
end1 = 4 == 4 = start2
end2 = 5 == 5 = start3
Example 2:

Input: pairs = [[1,3],[3,2],[2,1]]
Output: [[1,3],[3,2],[2,1]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 3 == 3 = start1
end1 = 2 == 2 = start2
The arrangements [[2,1],[1,3],[3,2]] and [[3,2],[2,1],[1,3]] are also valid.
Example 3:

Input: pairs = [[1,2],[1,3],[2,1]]
Output: [[1,2],[2,1],[1,3]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 2 == 2 = start1
end1 = 1 == 1 = start2
 

Constraints:

1 <= pairs.length <= 105
pairs[i].length == 2
0 <= starti, endi <= 109
starti != endi
No two pairs are exactly the same.
There exists a valid arrangement of pairs.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
87,397/130.8K
Acceptance Rate
66.8%
Topics
Senior Staff
Array
Depth-First Search
Graph Theory
Eulerian Circuit
Eulerian Path
Semi-Eulerian Graph
Weekly Contest 270
icon
Companies
Hint 1
Could you convert this into a graph problem?
Hint 2
Consider the pairs as edges and each number as a node.
Hint 3
We have to find an Eulerian path of this graph. Hierholzer’s algorithm can be used.
Similar Questions
Reconstruct Itinerary
Hard
Find if Path Exists in Graph
Easy
''')
