dx = [0,-1,0,1]
dy = [1,0,-1,0]
import sys
from collections import deque
def main():
    input = sys.stdin.readline
    R,C = map(int, input().split())
    lake = [list(input().strip()) for _ in range(R)]

    swans = []
    water = deque()                     # 오늘 녹일 얼음을 찾을 출발점(호수의 물 테두리)
    for y in range(R):
        for x in range(C):
            if lake[y][x] != 'X':
                water.append((x,y))
            if lake[y][x] == 'L':
                swans.append((x,y))

    (sx, sy), (tx, ty) = swans
    swan_visited = [[False]*C for _ in range(R)]
    swan_visited[sy][sx] = True
    swan_q = deque([(sx, sy)])
    day = 0

    ## 1. 백조 이동: 막힌 얼음은 내일 큐에 보관
    def check_meet():
        nonlocal swan_q
        # 다음날 탐색할 위치 큐
        next_q = deque()
        while swan_q:
            x, y = swan_q.popleft()
            if (x, y) == (tx, ty):
                return True
            for d in range(4):
                nx, ny = x+dx[d], y+dy[d]
                if 0 <= nx < C and 0 <= ny < R and not swan_visited[ny][nx]:
                    swan_visited[ny][nx] = True
                    if lake[ny][nx] == 'X':
                        next_q.append((nx, ny))   # 오늘 밤 녹으면 내일 여기서 출발
                    else:
                        swan_q.append((nx, ny))
        # 큐 스왑
        swan_q = next_q
        return False

    ## 2. 얼음 녹이기: 어제 녹은 칸(물 테두리)에서만 확인
    def melt():
        nonlocal water
        next_water = deque()
        while water:
            x, y = water.popleft()
            for d in range(4):
                nx, ny = x+dx[d], y+dy[d]
                if 0 <= nx < C and 0 <= ny < R and lake[ny][nx] == 'X':
                    lake[ny][nx] = '.'
                    next_water.append((nx, ny))
        water = next_water

    while not check_meet():
        melt()
        day += 1
    print(day)

main()
