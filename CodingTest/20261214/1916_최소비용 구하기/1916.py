"""
도시수 N, 1~N 번호 도시
A -> B 최소비용 버스, 반드시 도착하는 케이스만 존재
다익스트라
"""
import sys
import heapq
def main():
    input = sys.stdin.readline
    
    ## params init
    N = int(input().strip())
    M = int(input().strip())
    
    bus_dict = dict()
    for n in range(N+1):
        bus_dict[n] = list()
    for m in range(M):
        start, end, cost = map(int, input().split())   
        bus_dict[start].append((cost, end))
    
    A, B = map(int, input().split())
    INF = float("inf")
    city_cost = [INF] * (N+1)
    city_cost[A] = 0
    heap = [(0, A)]
    
    ## 다익스트라
    while heap:
        cost, now = heapq.heappop(heap)
        if cost > city_cost[now]:
            continue
        for bus_cost, city in bus_dict[now]:
            next_cost = cost + bus_cost
            if next_cost < city_cost[city]:
                city_cost[city] = next_cost
                heapq.heappush(heap, (next_cost, city))

    print(city_cost[B])
    
main()
