import sys
import heapq
def main():
    answer = 0
    
    input = sys.stdin.readline
    
    N = int(input().strip())
    meetings = []
    for m in range(N):
        start, end = map(int, input().split())
        heapq.heappush(meetings, [end, start]) 

    ## 식별 시간
    now = 0
    rooms = 0
    for m in range(N):
        end, start = heapq.heappop(meetings)
        
        if now <= start:
            rooms += 1
            now = end

    print(rooms)
main()
