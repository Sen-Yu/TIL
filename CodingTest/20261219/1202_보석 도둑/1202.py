"""
가방 여러개지만 가방에는 1개의 보석, 가방마다 무게제한 있음
-> 각 가방에 무게조건을 만족하는 최대한 비싼 보석1개넣고 최대가치인 경우의 가격리턴
-> 그리디
"""
import sys
import heapq
def main():
    input = sys.stdin.readline

    ## params init
    N, K = map(int, input().split())

    jewel = list()
    checked = list()
    for _ in range(N):
        m, v = map(int, input().split())
        heapq.heappush(jewel, (m,v))

    C = list()
    for _ in range(K):
        heapq.heappush(C, int(input().strip()))

    answer = 0

    while C:
        c = heapq.heappop(C)
        while jewel and jewel[0][0] <= c:
            m, v = heapq.heappop(jewel)
            heapq.heappush(checked, -v)
        if checked:
            answer += heapq.heappop(checked) * -1

    print(answer)

main()
