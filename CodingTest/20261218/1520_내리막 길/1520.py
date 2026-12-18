"""
현재 위치보다 낮은 지역으로만 이동가능
경로의 개수 구하기
"""
import sys
import heapq
dx = [0,1,0,-1]
dy = [-1,0,1,0]
def main():
    input = sys.stdin.readline
    
    ## params init
    M, N = map(int, input().split())
    maps = list()
    dist = [[0] * N for _ in range(M)]
    visited = [[False] * N for _ in range(M)]
    dist[0][0] = 1
    for _ in range(M):
       maps.append(list(map(int, input().split())))
    ## height,x, y
    history = list([(maps[0][0]*-1,0,0)])
    visited
    while history:
        h, x, y = heapq.heappop(history)
        if visited[y][x]:
            continue
        visited[y][x] = True
        for d in range(4):
            #맵 범위내, 높이가 더 낮은경우,최종위치 높이보다 높은경우 이동가능
            if 0 <= x+dx[d] < N and 0 <= y+dy[d] < M and maps[y][x] > maps[y+dy[d]][x+dx[d]] and maps[M-1][N-1] <= maps[y+dy[d]][x+dx[d]]:
                dist[y+dy[d]][x+dx[d]]+=dist[y][x]
                heapq.heappush(history,(maps[y+dy[d]][x+dx[d]]*-1, x+dx[d],y+dy[d]))
                
    answer = dist[M-1][N-1]
    print(answer) 

main()
