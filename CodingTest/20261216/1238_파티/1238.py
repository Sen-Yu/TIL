"""
왕복이 가장 오래걸리는 마을 N은 몇인가?
마을->X->마을 모든 최소 경로를 알아야함.
반드시 왕복하는 경로가 전부 존재함
도로 정보가 단방향이기에 편도마다 시간이 다르다.
두개의 다익스트라 시도 필요
1. 시작점 X, 다익스트라와
2. 시작점 X, 도로 방향성 반대의 다익스트라
"""
import sys
import heapq
INF = float("INF")
def main():
    input = sys.stdin.readline
    
    ## params init
    N, M, X = map(int, input().split())
    
    ## road_dict[n][0] = [순방향연결노드] , road_dict[n][1] = [역방향연결노드]
    road_dict = dict()
    ## dist[n][0] = 순방향 노드 최소시간, dist[n][1] = 역방향 노드 최소시간
    dist = [[INF] * 2 for _ in range(N+1)]
    dist[X][0] = dist[X][1] = 0
    
    for n in range(N+1):
        road_dict[n] = [[],[]]

    for m in range(M):
        start, end, time = map(int, input().split())
        road_dict[start][0].append((end, time))
        road_dict[end][1].append((start, time))
    
    
    def dijkstra(direction):

        heap = list([(0,X)])
        while heap:

            spent_time, now = heapq.heappop(heap)
            if spent_time > dist[now][direction]:
                continue
            
            for nexts, next_time in road_dict[now][direction]:
                arrival_time = spent_time + next_time

                if arrival_time < dist[nexts][direction]:
                    dist[nexts][direction] = arrival_time
                    heapq.heappush(heap, (arrival_time, nexts))
    
    for d in range(2):
        dijkstra(d)
        
    answer = -1
    for idx, time in enumerate(dist):
        if idx == 0:
            continue
        answer = max(answer, sum(time))
        
    print(answer)

main()
