import sys
from collections import deque 
dy = [0,-1,0,1]
dx = [1,0,-1,0]
def BFS(maze, n,m):
    queue = deque([(0,0)])
    order = list()
    step = 1
    isEnd = False
    while queue:
        y, x = queue.popleft()

        for d in range(4):
            if 0 <= y+dy[d] < n and 0 <= x+dx[d] < m and maze[y+dy[d]][x+dx[d]] == 1:
                maze[y+dy[d]][x+dx[d]] = maze[y][x]+1
                if y+dy[d] == n-1 and x+dx[d] == m-1 : 
                    break
                queue.append((y+dy[d], x+dx[d]))
        if isEnd:
            break

    return maze[n-1][m-1]

def main():
    input = sys.stdin.readline
    
    N,M = map(int, input().split())
    maze = list()
    
    for y in range(N):
        maze.append(list(map(int, input().strip())))
    print(BFS(maze, N, M))
        

main()
