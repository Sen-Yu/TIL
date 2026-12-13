"""
백준 1450 - 냅색문제 (정답 예시 코드)
https://www.acmicpc.net/problem/1450

아이디어: meet in the middle
1) 물건을 앞/뒤 절반으로 나눈다 (정렬 필요 없음)
2) 각 절반의 부분집합 합을 전부 만든다 → A, B (각 최대 2^15 = 32,768개)
3) B를 정렬한다
4) A의 합 a마다, B에서 C - a 이하인 개수를 bisect_right로 세서 더한다
시간: O(2^(N/2) * log 2^(N/2)) ≈ 3만 * 15
"""
import sys
import os
from bisect import bisect_right

# 로컬에서만 input.txt를 입력으로 사용 (백준에는 이 파일이 없어서 그냥 넘어감)
# run_cases.py로 돌릴 때(RUN_CASES=1)는 케이스 입력을 써야 하므로 건너뜀
_local_input = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
if os.path.exists(_local_input) and not os.environ.get("RUN_CASES"):
    sys.stdin = open(_local_input, encoding="utf-8")

input = sys.stdin.readline


def subset_sums(items):
    """items로 만들 수 있는 모든 부분집합의 합 (공집합 0 포함, 중복 유지)"""
    sums = [0]
    for w in items:
        sums += [s + w for s in sums]   # 기존 합 전부에 w를 넣은 경우를 뒤에 붙인다
    return sums


def main():
    N, C = map(int, input().split())
    weights = list(map(int, input().split()))

    A = subset_sums(weights[:N // 2])
    B = subset_sums(weights[N // 2:])
    B.sort()                            # bisect는 정렬된 리스트에서만 맞다

    answer = 0
    for a in A:
        answer += bisect_right(B, C - a)   # B에서 C - a 이하인 값의 개수
    print(answer)


main()
