import sys
import heapq
def main():
    input = sys.stdin.readline
    
    ## params init
    N = int(input().strip())
    M = int(input().strip())
    
    bus_dict = dict()
    route_dict = dict()
    
    for n in range(N+1):
        bus_dict[n] = list()
        route_dict[n] = list()
        
    for m in range(M):
        start, end, cost = map(int, input().split())   
        bus_dict[start].append((cost, end))
    
    A, B = map(int, input().split())
    INF = float("inf")
    city_cost = [INF] * (N+1)
    city_cost[A] = 0
    route_dict[A] = [A]
    heap = [(0, A, route_dict[A])]
    
    ## 다익스트라
    while heap:
        cost, now, route = heapq.heappop(heap)
        if cost > city_cost[now]:
            continue
        for bus_cost, city in bus_dict[now]:
            next_cost = cost + bus_cost
            if next_cost < city_cost[city]:
                city_cost[city] = next_cost
                route_dict[city] = route + [city]
                heapq.heappush(heap, (next_cost, city, route_dict[city]))

    print(city_cost[B])
    print(len(route_dict[B]))
    print(*route_dict[B])
    
main()
