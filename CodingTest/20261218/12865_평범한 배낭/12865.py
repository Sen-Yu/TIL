"""
모든 경우의 수 확인 필요 -> DP
"""
import sys

def main():
    input = sys.stdin.readline
    
    ## params init
    N, K = map(int, input().split())

    answer = 0
    things = dict()
    things[0] = 0
    
    for _ in range(N):
        W, V = map(int, input().split())
        
        for w, v in list(things.items()):
            if w+W <= K:
                things[w+W] = max(things.get(w+W,0), V+v)
                answer = max(answer, V+v)
            
    print(answer) 

main()
