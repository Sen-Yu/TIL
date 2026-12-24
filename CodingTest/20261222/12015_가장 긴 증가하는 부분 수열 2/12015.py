"""
길이마다 증가 수열 마지막 값 중 가장 작은 값 하나만 저장
tails[i] = 길이 i+1 증가 수열의 마지막 값 중 최솟값 -> 항상 오름차순

1. x가 tails의 모든 값보다 크면 -> 뒤에 붙임 (가장 긴 길이 + 1)
2. 아니면 x 이상인 첫 자리를 x로 바꿈 (같은 길이, 더 작은 마지막 값)
3. 정답 = tails 길이

N 최대 100만 -> 자리는 이분탐색 (bisect_left)
"""
import sys
from bisect import bisect_left

def main():
    input = sys.stdin.readline

    ## params init
    N = int(input().strip())
    A = list(map(int, input().split()))
    tails = []

    for x in A:
        ## x 이상인 첫 자리
        idx = bisect_left(tails, x)
        ## 1. 모두보다 크면 뒤에 붙임
        if idx == len(tails):
            tails.append(x)
        ## 2. 그 자리를 x로 바꿈
        else:
            tails[idx] = x

    ## 3. 가장 긴 길이
    answer = len(tails)
    print(answer)

main()
