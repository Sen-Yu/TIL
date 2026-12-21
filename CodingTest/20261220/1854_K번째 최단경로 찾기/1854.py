"""
각도시로 가는 k번째 최단경로 구하기
각 도시마다 dist 값 저장해놓기 -> dist max힙으로 저장해서 k개까지만 유지하기
"""
import sys
import heapq
def main():
    input = sys.stdin.readline

    ## params init
    n, m, k = map(int, input().split())

    roads = dict()      ## dist-list
    dist = dict()       ## dist-heapq
    for _ in range(1,n+1):
        roads[_] = list()
        dist[_] = list()

    for _ in range(m):
        a,b,c = map(int, input().split())
        roads[a].append((c,b))

    ## cost, city
    queue = list([(0,1)])
    dist[1].append(0)
    while queue:
        cost, now = heapq.heappop(queue)

        if len(dist[now]) >= k and cost > -dist[now][0]:
            continue

        for next_cost, next_city in roads[now]:
            new_cost = cost + next_cost

            if len(dist[next_city]) < k:
                heapq.heappush(dist[next_city], -new_cost)
                heapq.heappush(queue, (new_cost, next_city))

            elif new_cost < -dist[next_city][0]:
                heapq.heappushpop(dist[next_city], -new_cost)
                heapq.heappush(queue, (new_cost, next_city))

    for _ in range(1,n+1):
        if len(dist[_])  >= k :
            print(-dist[_][0])
        else:
            print(-1)

main()
