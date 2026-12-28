from lc import *

# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/solutions/?envType=daily-question&envId=2026-12-29

'''
class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        vector<int> req(n), memo(1 << n, -1);
        for(auto& edge : edges)
            req[edge[1]] |= (1 << edge[0]);
        return [&](this auto go, int mask) -> int {
            if(memo[mask] != -1) return memo[mask];
            for(int nxt = memo[mask] = 0; nxt < n; nxt++)
                if((mask >> nxt & 1) == 0 && (req[nxt] & mask) == req[nxt])
                    memo[mask] = max(memo[mask], (__builtin_popcount(mask) + 1) * score[nxt] + go(mask | (1 << nxt)));
            return memo[mask];
        }(0);
    }
};
'''

class Solution: # TLE
    def maxProfit(self, n: int, e: List[List[int]], c: List[int]) -> int:
        return(f:=cache(lambda m:max([f(m|2**i)-~m.bit_count()*v for i,v in enumerate(c)if m&(p:=sum(2**u for u,w in e if w==i))+2**i==p],default=0)))(0)

class Solution:
    def maxProfit(self, n: int, e: List[List[int]], c: List[int]) -> int:
        import numpy as q;g=[(2**i,sum(2**u for u,w in e if w==i),v)for i,v in enumerate(c)];d=q.r_[[0]*2**n];l=[q.r_[0]];[l.append(q.unique(q.hstack([q.maximum.at(d,s+b,d[s]-~k*v)or s+b for b,p,v in g for s in[x[x&p+b==p]]])))for k,x in zip(range(n),l)];return int(d[-1])

class Solution:
    def maxProfit(self, n: int, e: List[List[int]], c: List[int]) -> int:
        r=[(2**i,sum(2**u for u,w in e if w==i),v)for i,v in enumerate(c)];return(f:=cache(lambda m:max([f(m|b)-~m.bit_count()*v for b,p,v in r if m&p+b==p],default=0)))(0);

class Solution:
    def maxProfit(self, n: int, e: List[List[int]], c: List[int]) -> int:
        r=[(2**i,sum(2**u for u,w in e if w==i),v)for i,v in enumerate(c)];return(f:=cache(lambda m:max([f(m|b)-~m.bit_count()*v for b,p,v in r if m&p+b==p]+[0])))(0)

class Solution:
    def maxProfit(self, n: int, e: List[List[int]], c: List[int]) -> int:
        r=[(2**i,sum((w==i)<<u for u,w in e),v)for i,v in enumerate(c)];return(f:=cache(lambda m,k=1:max([f(m|b,k+1)+k*v for b,p,v in r if m&p+b==p]+[0])))(0)

class Solution:
    def maxProfit(self, n: int, e: List[List[int]], c: List[int]) -> int:
        return(f:=cache(lambda m,k=1,r=[(2**i,sum((w==i)<<u for u,w in e),v)for i,v in enumerate(c)]:max([f(m|b,k+1)+k*v for b,p,v in r if m&p+b==p]+[0])))(0)

test('''
3530. Maximum Profit from Valid Topological Order in DAG
Hard
Topics
premium lock icon
Companies
Hint
You are given a Directed Acyclic Graph (DAG) with n nodes labeled from 0 to n - 1, represented by a 2D array edges, where edges[i] = [ui, vi] indicates a directed edge from node ui to vi. Each node has an associated score given in an array score, where score[i] represents the score of node i.

You must process the nodes in a valid topological order. Each node is assigned a 1-based position in the processing order.

The profit is calculated by summing up the product of each node's score and its position in the ordering.

Return the maximum possible profit achievable with an optimal topological order.

A topological order of a DAG is a linear ordering of its nodes such that for every directed edge u → v, node u comes before v in the ordering.

 

Example 1:

Input: n = 2, edges = [[0,1]], score = [2,3]

Output: 8

Explanation:



Node 1 depends on node 0, so a valid order is [0, 1].

Node    Processing Order    Score   Multiplier  Profit Calculation
0   1st 2   1   2 × 1 = 2
1   2nd 3   2   3 × 2 = 6
The maximum total profit achievable over all valid topological orders is 2 + 6 = 8.

Example 2:

Input: n = 3, edges = [[0,1],[0,2]], score = [1,6,3]

Output: 25

Explanation:



Nodes 1 and 2 depend on node 0, so the most optimal valid order is [0, 2, 1].

Node    Processing Order    Score   Multiplier  Profit Calculation
0   1st 1   1   1 × 1 = 1
2   2nd 3   2   3 × 2 = 6
1   3rd 6   3   6 × 3 = 18
The maximum total profit achievable over all valid topological orders is 1 + 6 + 18 = 25.

 

Constraints:

1 <= n == score.length <= 22
1 <= score[i] <= 105
0 <= edges.length <= n * (n - 1) / 2
edges[i] == [ui, vi] denotes a directed edge from ui to vi.
0 <= ui, vi < n
ui != vi
The input graph is guaranteed to be a DAG.
There are no duplicate edges.
 
Seen this question in a real interview before?
1/6
Yes
No
Accepted
7,477/23.8K
Acceptance Rate
31.4%
Topics
Senior Staff
Array
Dynamic Programming
Bit Manipulation
Graph Theory
Topological Sort
Bitmask
Biweekly Contest 155
icon
Companies
Hint 1
Use bitmask dynamic programming.
Hint 2
States are mask = (bits such that if a bit is set, it means the corresponding node is removed).
Hint 3
Try maintaining the degrees across function calls.
''')
