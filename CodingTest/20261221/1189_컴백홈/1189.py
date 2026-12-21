"""
최단경로 X, K경로
"""
import sys
dx = [0,1,0,-1]
dy = [1,0,-1,0]
def main():
    input = sys.stdin.readline
    global K, answer
    answer = 0
    ## params init
    R, C, K = map(int, input().split())
    maps = [list(input().strip()) for _ in range(R)]
    
    visited = [[False] * C for _ in range(R)]
    visited[R-1][0] = True
    ## 5*5 = 25가 최대
    def dfs(x,y,visited,turn):
        global answer
        if x == C-1 and y == 0 and turn == K:
            answer += 1
            return True
        elif turn > K:
            return False
        
        for d in range(4):
            nx, ny = x+dx[d], y+dy[d]
            if 0 <= nx < C and 0 <= ny < R and maps[ny][nx] != "T" and not visited[ny][nx]:
                visited[ny][nx] = True
                dfs(nx,ny,visited,turn+1)
                visited[ny][nx] = False
        return False
    
    dfs(0,R-1,visited,1)
    print(answer)
    
main()
