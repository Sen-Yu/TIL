"""
1 -> N으로 갈때 두개의 정점을 반드시 거치는 최소 비용은?

다익스트라로 하되 
거친 길에 두 정점이 있어야한다.

엣지케이스: 반드시 거치는 정점을 방문하기위해서 방문했던 정점을 다시 방문할 수 있다.
상태표시에 두정점을 방문했는지 상태 표시 필요
0: 미방문, 1: 첫번째 방문, 2: 2번째 방문 3: 둘다 방문
-> 0b11 -
dist[node][state] = 0~INF

"""
import sys
import heapq
def main():
    input = sys.stdin.readline
    
    ## params init
    N, E = map(int, input().split())
    
    INF = float("INF")
    dist = [[INF]*4 for _ in range(N+1)]
    
    road_dict = dict()
    
    for idx in range(N+1):
        road_dict[idx] = list()
        
    for _ in range(E):
        a, b, c = map(int, input().split())
        road_dict[a].append((b,c))
        road_dict[b].append((a,c))

    must_visit_nodes = dict()
    tmp = list(map(int, input().split()))
    start_state = 0
    for idx, node in enumerate(tmp):
        must_visit_nodes[node] = idx
        if node == 1:
            start_state = start_state | (1 << must_visit_nodes[node])
    
    answer = -1

    ## 거리, 시작지점, 방문상태
    heap = list([(0, 1, start_state)])
    ## 1번정점, 시작 상태
    dist[1][start_state] = 0
    
    while heap:
        distance, now_node, now_state = heapq.heappop(heap)
        
        if distance > dist[now_node][now_state]:
            continue
        if now_node == N and now_state == 0b11:
            answer = distance
            break
        
        for next_node, next_distance in road_dict[now_node]:
            arrival_distance = distance + next_distance
            next_state = now_state
            if next_node in must_visit_nodes:
                next_state = now_state | (1 << must_visit_nodes[next_node])
            
            if arrival_distance < dist[next_node][next_state]:
                dist[next_node][next_state] = arrival_distance
                heapq.heappush(heap, (arrival_distance,next_node,next_state))
    
    print(answer)

main()
