import sys
from collections import deque
def main():
    input = sys.stdin.readline
    
    N, M, V = map(int, input().split())
    graph  = [[-1] * (N+1) for _ in range(N+1)]
    
    for _ in range(M):
        s,e = map(int, input().split())
        graph[s][e] = 1
        graph[e][s] = 1
    
    def DFS(start):
        visited = [False] * (N+1)
        order = []
        stack = [start]
        
        while stack:
            now = stack.pop()
            if visited[now]:              # 꺼낼 때 체크
                continue
            visited[now] = True
            order.append(now)
            
            for next in range(N,0,-1):
                if graph[now][next] == 1 and not visited[next]:
                    stack.append(next)
        return order
    
    def BFS(start):
        visited = [False] * (N+1)
        order = []
        queue = deque([start])
        visited[start] = True
        
        while queue:
            now = queue.popleft()
            order.append(now)
            for next in range(1,N+1):
                if graph[now][next] == 1 and not visited[next]:
                    queue.append(next)
                    visited[next] = True
        
        return order
    
    
    answer = [DFS(V), BFS(V)]
    for a in answer:
        print(*a)
main()
