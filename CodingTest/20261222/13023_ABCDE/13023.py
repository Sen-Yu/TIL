import sys
def main():
    input = sys.stdin.readline

    ## params init
    N, M = map(int, input().split())
    info = dict()
    for n in range(N):
        info[n] = list()
    for _ in range(M):
        a, b = map(int, input().split())
        info[a].append(b)
        info[b].append(a)
    visited = [False] * N
    
    def dfs(start, turn):
        if turn >= 5:
            return True
        for node in info[start]:
            if not visited[node]:
                visited[node] = True
                if dfs(node, turn+1):
                    return True
                visited[node] = False
        
        return False
    
    answer = 0
    for n in range(N):
        visited[n] = True
        if dfs(n, 1):
            answer = 1
            break
        visited[n] = False
    
    print(answer)
    
main()
