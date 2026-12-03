from lc import *

# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/discuss/1149266/Python3-topological-sort/1265574

class Solution:
    def sortItems(self, n: int, m: int, g: List[int], b: List[List[int]]) -> List[int]:
        u,v,p,q = [0]*(m+n),[0]*n,{},{}
        def f(g,d):
            r = []
            s = [k for k in range(len(d)) if d[k]==0]
            while s: 
                n = s.pop()
                r.append(n)
                for i in g.get(n,[]):
                    d[i] -= 1
                    if d[i]==0:
                        s.append(i)
            return r
        for i in range(n):
            if g[i]==-1:
                g[i] = i+m
        for i,x in enumerate(b):
            for j in x: 
                if g[j]!=g[i]: 
                    p.setdefault(g[j],[]).append(g[i])
                    u[g[i]] += 1
                q.setdefault(j,[]).append(i)
                v[i] += 1
        a = {x:i for i,x in enumerate(f(p,u))}
        b = {x:i for i,x in enumerate(f(q,v))}
        return len(a)==m+n and len(b)==n and sorted(range(n),key=lambda x:(a[g[x]],b[x])) or []

class Solution:
    def sortItems(self, n: int, m: int, g: List[int], b: List[List[int]]) -> List[int]:
        u,v,p,q = [0]*(m+n),[0]*n,{},{}
        f=lambda g,d:next((r for _ in count() if not(q and(n:=q.pop(),r.append(n),[(setitem(d,i,d[i]-1),d[i]==0 and q.append(i))for i in g.get(n,[])]))),(r:=[],q:=[k for k in range(len(d)) if d[k]==0]))
        [g[i]==-1 and setitem(g,i,i+m)for i in range(n)]
        [(g[j]!=g[i] and (p.setdefault(g[j],[]).append(g[i]),setitem(u,g[i],u[g[i]]+1)),q.setdefault(j,[]).append(i),setitem(v,i,v[i]+1))for i,x in enumerate(b)for j in x]
        a,b={x:i for i,x in enumerate(f(p,u))},{x:i for i,x in enumerate(f(q,v))}
        return len(a)==m+n and len(b)==n and sorted(range(n),key=lambda x:(a[g[x]],b[x])) or []

class Solution:
    def sortItems(self, n: int, m: int, g: List[int], b: List[List[int]]) -> List[int]:
        u,v,p,q=[0]*(m+n),[0]*n,{},{};[g[i]==-1 and setitem(g,i,i+m)for i in range(n)];[(g[j]!=g[i] and (p.setdefault(g[j],[]).append(g[i]),setitem(u,g[i],u[g[i]]+1)),q.setdefault(j,[]).append(i),setitem(v,i,v[i]+1))for i,x in enumerate(b)for j in x];f=lambda g,d:next((r for _ in count() if not(q and(n:=q.pop(),r.append(n),[(setitem(d,i,d[i]-1),d[i]==0 and q.append(i))for i in g.get(n,[])]))),(r:=[],q:=[k for k in range(len(d)) if d[k]==0]));a={x:i for i,x in enumerate(f(p,u))};b={x:i for i,x in enumerate(f(q,v))};return len(a)==m+n and len(b)==n and sorted(range(n),key=lambda x:(a[g[x]],b[x]))or[]

# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/discuss/1149266/Python3-topological-sort/1265574

class Solution:
    def sortItems(self, n: int, m: int, g: List[int], b: List[List[int]]) -> List[int]:
        def f(o,e):
            r,c = {k:[] for k in o},Counter({k:0 for k in o})
            [r[a].append(b) or c.update({b:1}) for a,b in e if a in o and b in o]
            t = [k for k,v in c.items() if v<=0]
            [c.update({k:-1}) or c[k]==0 and t.append(k) for d in t for k in r[d]]
            return len(t)==len(r) and t or []
        g = [m+i if x==-1 else x for i,x in enumerate(g)]
        u = {(g[x],i) for i,j in zip(g,b) for x in j if g[x]!=i}
        v = {(x,i) for i,j in enumerate(b) for x in j}
        a = {x:i for i,x in enumerate(f({*g},u))}
        b = {x:i for i,x in enumerate(f({*range(n)},v))}
        return len(a)==len({*g}) and len(b)==n and sorted(range(n),key=lambda x:(a[g[x]],b[x])) or []

class Solution:
    def sortItems(self, n: int, m: int, g: List[int], s: List[List[int]]) -> List[int]:
        w,f=enumerate,lambda o,e:(r:={k:[]for k in o},c:=Counter({k:0 for k in o}),[r[a].append(b)or c.update({b:1})for a,b in e if a in o and b in o],t:=[k for k,v in c.items()if v<=0],[c.update({k:-1})or c[k]==0 and t.append(k)for d in t for k in r[d]],len(t)==len(r)and t or[])[-1];(g:=[m+i if x==-1 else x for i,x in w(g)],u:={(g[x],i)for i,j in zip(g,s)for x in j if g[x]!=i},v:={(x,i)for i,j in w(s)for x in j},a:={x:i for i,x in w(f(g,u))},b:={x:i for i,x in w(f(range(n),v))});return len(a)==len({*g})and len(b)==n and sorted(range(n),key=lambda x:(a[g[x]], b[x]))or[]

class Solution:
    def sortItems(self, n: int, m: int, g: List[int], b: List[List[int]]) -> List[int]:
        s,e=setitem,enumerate;u,v,p,h=[0]*(m+n),[0]*n,{},{};[g[i]<0 and s(g,i,i+m)for i in range(n)];[(g[i]!=g[j] and (p.setdefault(g[j],[]).append(g[i]),s(u,g[i],u[g[i]]+1)),h.setdefault(j,[]).append(i),s(v,i,v[i]+1))for i,x in e(b)for j in x];f=lambda g,d:(r:=[],q:=[i for i,x in e(d)if not x],[(r.append(x),[(s(d,y,d[y]-1),d[y]==0 and q.append(y))for y in g.get(x,[])])for x in q],r)[-1];a=f(p,u);c=f(h,v);a={x:i for i,x in e(a)};c={x:i for i,x in e(c)};return sorted(range(n),key=lambda x:(a[g[x]],c[x]))if len(a)==m+n and len(c)==n else[]

class Solution:
    def sortItems(self, n: int, m: int, g: List[int], b: List[List[int]]) -> List[int]:
        r,s,e=range,setitem,enumerate;u,v,p,h=[0]*(m+n),[0]*n,{},{};[g[i]<0 and s(g,i,i+m)for i in r(n)];[(g[i]!=g[j]and(p.setdefault(g[j],[]).append(g[i]),s(u,g[i],u[g[i]]+1)),h.setdefault(j,[]).append(i),s(v,i,v[i]+1))for i,x in e(b)for j in x];f=lambda o,d:(t:=[],q:=[i for i,x in e(d)if not x],[(t.append(x),[(s(d,y,d[y]-1),d[y]==0 and q.append(y))for y in o.get(x,[])])for x in q],t)[-1];a={x:i for i,x in e(f(p,u))};c={x:i for i,x in e(f(h,v))};return sorted(r(n),key=lambda x:(a[g[x]],c[x]))if len(a)==m+n and len(c)==n else[]

class Solution:
    def sortItems(self,n:int,m:int,g:List[int],b:List[List[int]])->List[int]:
        r,s,e=range,setitem,enumerate;u,v,p,h=[0]*(m+n),[0]*n,{},{};[g[i]<0 and s(g,i,i+m)for i in r(n)];[(g[i]!=g[j]and(p.setdefault(g[j],[]).append(g[i]),s(u,g[i],u[g[i]]+1)),h.setdefault(j,[]).append(i),s(v,i,v[i]+1))for i,x in e(b)for j in x];f=lambda o,d:(t:=[],q:=[i for i,x in e(d)if not x],[(t.append(x),[(s(d,y,d[y]-1),d[y]==0 and q.append(y))for y in o.get(x,[])])for x in q],t)[-1];a={x:i for i,x in e(f(p,u))};c={x:i for i,x in e(f(h,v))};return m+n==len(a)and n==len(c)and sorted(r(n),key=lambda x:(a[g[x]],c[x]))or[]

class Solution:
    def sortItems(self,n:int,m:int,g:List[int],b:List[List[int]])->List[int]:
        k=[~x or n+i for i,x in enumerate(g)];p=defaultdict(list,enumerate(b));[u!=k[j]!=p[u].append(k[j])for u,l in zip(k,b)for j in l];a={};f=lambda x:a.setdefault(x,([f(y)for y in p.pop(x,())],len(a))[1]);z=[*zip(map(f,k),map(f,r:=range(n)),r)];return[i for*_,i in sorted(z)]*all(z[j]<t for t,l in zip(z,b)for j in l)

test('''
1203. Sort Items by Groups Respecting Dependencies
Hard

941

140

Add to List

Share
There are n items each belonging to zero or one of m groups where group[i] is the group that the i-th item belongs to and it's equal to -1 if the i-th item belongs to no group. The items and the groups are zero indexed. A group can have no item belonging to it.

Return a sorted list of the items such that:

The items that belong to the same group are next to each other in the sorted list.
There are some relations between these items where beforeItems[i] is a list containing all the items that should come before the i-th item in the sorted array (to the left of the i-th item).
Return any solution if there is more than one solution and return an empty list if there is no solution.

 

Example 1:



Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
Output: [6,3,4,1,5,2,0,7]
Example 2:

Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3],[],[4],[]]
Output: []
Explanation: This is the same as example 1 except that 4 needs to be before 6 in the sorted list.
 

Constraints:

1 <= m <= n <= 3 * 10^4
group.length == beforeItems.length == n
-1 <= group[i] <= m - 1
0 <= beforeItems[i].length <= n - 1
0 <= beforeItems[i][j] <= n - 1
i != beforeItems[i][j]
beforeItems[i] does not contain duplicates elements.
Accepted
21,078
Submissions
37,535
Seen this question in a real interview before?

Yes

No
Think of it as a graph problem.
We need to find a topological order on the dependency graph.
Build two graphs, one for the groups and another for the items.
''',check=lambda res,exp,*args:set(res)==set(exp))
