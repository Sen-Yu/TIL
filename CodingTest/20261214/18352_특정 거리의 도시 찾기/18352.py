"""
단방향 도로
"""
import sys
from collections import deque
import heapq
def main():
    input = sys.stdin.readline
    
    N, M, K, X = map(int, input().split())
    
    answer = list()
    road = dict()
    
    
    for n in range (1,N+1):
        road[n] = list()
    
    for _  in range (M):
        a, b = map(int,input().split())
        road[a].append(b)
    
    
    visited = set([X])
    queue = deque([(X,0)])
    turn = 0
    while queue:
        now, turn = queue.popleft()
        
        if turn == K:
            heapq.heappush(answer,now)
        elif turn > K:
            break
        
        for nexts in road[now]:
            if nexts not in visited:
                queue.append((nexts, turn+1))
                visited.add(nexts)
                
    
    if turn < K :
        print(-1)
    else:
        for idx in range(len(answer)):
            print(heapq.heappop(answer))
    
main()
