"""
LIS 길이 + 실제 수열 출력
tails[i] = 길이 i+1 증가 수열의 마지막 값 중 최솟값 -> 길이만 정확, 수열은 아님
pos[i] = A[i]가 들어간 자리 -> 수열 복원용

1. 앞에서부터 bisect_left로 자리 찾아 tails 갱신, 자리는 pos에 기록
2. 뒤에서부터 자리 (길이-1), (길이-2), ... 0 순서로 하나씩 줍기
3. 뒤집어서 출력
"""
import sys
from bisect import bisect_left

def main():
    input = sys.stdin.readline

    ## params init
    N = int(input().strip())
    A = list(map(int, input().split()))
    tails = []
    pos = []

    ## 1. tails 갱신 + 자리 기록
    for x in A:
        idx = bisect_left(tails, x)
        if idx == len(tails):
            tails.append(x)
        else:
            tails[idx] = x
        pos.append(idx)

    ## 2. 뒤에서부터 필요한 자리 줍기
    need = len(tails) - 1
    answer = []
    for i in range(N - 1, -1, -1):
        if pos[i] == need:
            answer.append(A[i])
            need -= 1

    ## 3. 뒤집어서 출력
    answer.reverse()
    print(len(answer))
    print(*answer)

main()
