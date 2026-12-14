"""
지름길은 학교 위치 D를 넘는지점이 존재-> 하지만 조건에 반대방향 지름길없음

지름길의 거리가 일반거리보다 긴경우가 있는가?(지름길이 지름길이 아닌경우) 조건에는 없음
지름길은 일방 통행

데이터 초기화
지름길 dict: 시작지점 기준으로 
지름길 시작지점 리스트: set으로 입력 중복 거르고, list로 치환, 오름차순 정렬, bisect_right로 다음 지름길 지점 확인하기 
bfs()
    큐에 시작지점 0 넣음
    다음 지름길 있는지 확인
    if bisect_right < N:
        nexts = 지름길 시작지점 리스트[bisect_right index]
        for cut in 지름길dict[nexts]:
        
    else:
        다음 지름길 없기에 계산하기

"""
import sys
from collections import deque
from bisect import bisect_left
def main():
    input = sys.stdin.readline
    
    N, D = map(int, input().split())
    shortcuts_dict = dict()
    
    for _ in range(N):
        start, end, distance = map(int, input().split())
        if end > D: continue
        elif start not in shortcuts_dict:
            shortcuts_dict[start] = list()
            
        shortcuts_dict[start].append((end, distance))
    shortcuts_dict[D] = list([(D+1,0)])
    shortcuts_list = sorted(list(shortcuts_dict.keys()))
    length = len(shortcuts_list)
    
    ## (시작지점, 현재 이동거리) 넣기
    queue  = deque([(0,0)])
    answer = D
    
    while queue:
        end, distance = queue.popleft()
        nexts_idx = bisect_left(shortcuts_list, end)
        if  nexts_idx < length:
            ## 현재 위치에서 갈수있는 다음 지름길들
            for next_start_idx in range(nexts_idx,  length):
                next_start = shortcuts_list[next_start_idx]
                ## 다음 지름길들 확인하기 
                for start, cost in shortcuts_dict[next_start]:
                    ## 현재 지점부터 다음지름길까지의 거리 + 지름길 거리
                    next_distance = distance + (next_start - end) + cost
                    ## 현재 지름길로 이동해도 현재 최소 이동거리보다 길면 빠르게 탈락시키기
                    if next_distance >= answer:
                        continue
                    queue.appendleft((start,  next_distance))
            
        else:
            answer = min(answer, distance)
        
    print(answer)
main()
