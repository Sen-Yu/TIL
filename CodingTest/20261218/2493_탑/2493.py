"""
왼쪽 탑들 중 신호 받을 후보만 스택에 남기기
새 탑보다 낮은 탑은 앞으로도 신호 못 받음 -> 스택에서 제거

1. 스택 맨 위 탑이 지금 탑보다 낮으면 pop
2. 남은 맨 위 탑이 수신탑, 비었으면 0
3. 지금 탑 번호 push
"""
import sys

def main():
    input = sys.stdin.readline

    ## params init
    N = int(input().strip())
    signals = list(map(int, input().split()))
    answer = []
    ## 탑 번호(1부터) 저장
    heights = []

    for idx in range(1, N + 1):
        height = signals[idx - 1]
        ## 1. 지금 탑보다 낮은 후보 제거
        while heights and signals[heights[-1] - 1] < height:
            heights.pop()
        ## 2. 수신탑
        if heights:
            answer.append(heights[-1])
        else:
            answer.append(0)
        ## 3. 지금 탑 후보로 추가
        heights.append(idx)

    print(*answer)

main()
