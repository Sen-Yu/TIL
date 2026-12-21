"""
"""
import sys
def main():
    input = sys.stdin.readline
    
    ## params init
    N, M, R = map(int, input().split())
    
    edges = dict()
    visited = [0]*(N+1)
    for n in range(1,N+1):
        edges[n] = list()
        
    for m in range(M):
        u, v = map(int, input().split())
        edges[u].append(v)
        edges[v].append(u)
    
    for n in range(1,N+1):
        edges[n].sort()
    stack = list([R])
    turn = 1
    while stack:
        now = stack.pop()
        if visited[now] > 0:
            continue
        visited[now] = turn
        turn+=1
        for idx in range(len(edges[now])-1,-1,-1):
            node = edges[now][idx]
            if visited[node] == 0:
                stack.append(node)
    
    print('\n'.join(map(str, visited[1:])))
    
main()
